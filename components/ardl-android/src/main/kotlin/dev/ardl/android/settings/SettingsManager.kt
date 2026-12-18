package dev.ardl.android.settings

import android.content.ContentResolver
import android.content.Context
import android.content.pm.PackageManager
import android.provider.Settings
import dev.ardl.logic.AppliedSetting
import dev.ardl.logic.CommandRunner
import dev.ardl.logic.Namespace
import dev.ardl.logic.SettingChange
import dev.ardl.logic.SettingKey
import dev.ardl.logic.SettingsPlan
import java.io.File

/**
 * Reversible Settings.System/Secure/Global writes.
 *
 * Path 1 (preferred): direct ContentResolver writes. SYSTEM needs WRITE_SETTINGS (user
 *   toggle) and only accepts public keys on API 23+; SECURE/GLOBAL need
 *   WRITE_SECURE_SETTINGS, grantable once with
 *   `adb shell pm grant <pkg> android.permission.WRITE_SECURE_SETTINGS` (pattern used by
 *   SystemUITuner2 — KB `systemuituner:*`).
 * Path 2 (fallback): `settings put` through a privileged [CommandRunner] (Shizuku/root),
 *   which also covers hidden SYSTEM keys.
 * Every apply is journaled to [journal] so [restoreAll] can undo it, e.g. from safe mode.
 */
class SettingsManager(private val context: Context, private val runner: CommandRunner? = null,
                      private val journal: File = File(context.filesDir, "ardl-settings-journal.tsv")) {
    private val cr: ContentResolver get() = context.contentResolver

    fun canWriteSecure() = context.checkSelfPermission("android.permission.WRITE_SECURE_SETTINGS") ==
        PackageManager.PERMISSION_GRANTED

    fun canWriteSystem() = Settings.System.canWrite(context)

    fun get(k: SettingKey): String? = when (k.ns) {
        Namespace.SYSTEM -> Settings.System.getString(cr, k.key)
        Namespace.SECURE -> Settings.Secure.getString(cr, k.key)
        Namespace.GLOBAL -> Settings.Global.getString(cr, k.key)
    } ?: runner?.run("settings get ${k.ns.cli} ${k.key}")?.takeIf { it.isSuccess }?.let { SettingsPlan.parseGet(it.text) }

    private fun putDirect(k: SettingKey, v: String?): Boolean = runCatching {
        when (k.ns) {
            Namespace.SYSTEM -> canWriteSystem() && Settings.System.putString(cr, k.key, v)
            Namespace.SECURE -> canWriteSecure() && Settings.Secure.putString(cr, k.key, v)
            Namespace.GLOBAL -> canWriteSecure() && Settings.Global.putString(cr, k.key, v)
        }
    }.getOrDefault(false)  // IllegalArgumentException for non-public SYSTEM keys on 23+

    /** Apply and journal. Returns the snapshot of previous values (also persisted). */
    @Synchronized
    fun apply(changes: List<SettingChange>): List<AppliedSetting> {
        val plan = SettingsPlan(changes)
        val snapshot = plan.snapshot(::get)
        val cmds = plan.applyCommands()
        changes.forEachIndexed { i, c ->
            val ok = c.newValue != null && putDirect(c.target, c.newValue)
            if (!ok) {
                val r = runner?.run(cmds[i]) ?: error("no permission and no privileged runner for ${c.target}")
                check(r.isSuccess) { "settings write failed for ${c.target}: ${r.err.joinToString()}" }
            }
        }
        journal.appendText(SettingsPlan.encode(snapshot) + "\n")
        return snapshot
    }

    /** Undo everything journaled (newest first) and clear the journal. */
    @Synchronized
    fun restoreAll(): Int {
        if (!journal.exists()) return 0
        val applied = SettingsPlan.decode(journal.readText())
        // keep only the oldest snapshot per key = the user's original value
        val original = LinkedHashMap<SettingKey, AppliedSetting>()
        applied.forEach { original.putIfAbsent(it.target, it) }
        original.values.forEach { a ->
            if (a.previous != null && putDirect(a.target, a.previous)) return@forEach
            SettingsPlan.restoreCommands(listOf(a)).forEach { runner?.run(it) }
        }
        journal.delete()
        return original.size
    }
}
