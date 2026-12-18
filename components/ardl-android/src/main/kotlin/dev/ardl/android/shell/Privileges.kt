package dev.ardl.android.shell

import android.content.Context
import android.content.pm.PackageManager
import dev.ardl.logic.CommandRunner
import dev.ardl.logic.Privilege
import dev.ardl.logic.ShellResult

/** Unprivileged runner (app uid) — still useful for getprop, cmd that need no permission. */
object AppShell : CommandRunner {
    override val privilege = Privilege.NONE
    override fun run(vararg commands: String): ShellResult {
        val p = ProcessBuilder("sh", "-c", commands.joinToString("\n")).start()
        val out = p.inputStream.bufferedReader().readLines()
        val err = p.errorStream.bufferedReader().readLines()
        return ShellResult(p.waitFor(), out, err)
    }
}

/**
 * Picks the least-privileged runner that satisfies [needed] — prefer Shizuku(adb) over
 * root when both work, so the app keeps functioning on unrooted phones with Shizuku.
 */
class PrivilegeSelector(private val context: Context, private val shizuku: ShizukuShell? = null) {
    fun hasPermission(p: String) = context.checkSelfPermission(p) == PackageManager.PERMISSION_GRANTED

    fun best(needed: Privilege): CommandRunner? {
        if (needed == Privilege.NONE) return AppShell
        if (needed.rank <= Privilege.ADB.rank && shizuku != null && ShizukuShell.isGranted()) return shizuku
        if (shizuku != null && ShizukuShell.isGranted() && shizuku.privilege == Privilege.SHIZUKU_ROOT) return shizuku
        if (RootShell.cachedGranted() == true || runCatching { RootShell.isGranted() }.getOrDefault(false)) return RootShell
        return null
    }
}
