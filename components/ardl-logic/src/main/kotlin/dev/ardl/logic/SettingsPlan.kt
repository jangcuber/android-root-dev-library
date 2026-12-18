package dev.ardl.logic

/**
 * Reversible changes to Settings.System / Secure / Global.
 * Every apply records the previous value so it can be restored exactly — including
 * "key did not exist" (restored with `settings delete`).
 */
enum class Namespace(val cli: String) { SYSTEM("system"), SECURE("secure"), GLOBAL("global") }

data class SettingKey(val ns: Namespace, val key: String) {
    init { require(Regex("^[A-Za-z0-9_.:-]+$").matches(key)) { "unsafe settings key: $key" } }
    override fun toString() = "${ns.cli}/$key"
}

data class SettingChange(val target: SettingKey, val newValue: String?)

/** previous == null means the key was absent. */
data class AppliedSetting(val target: SettingKey, val previous: String?, val applied: String?)

class SettingsPlan(private val changes: List<SettingChange>) {

    /** Shell commands (usable via adb/Shizuku/root) to apply the plan. */
    fun applyCommands(): List<String> = changes.map { c ->
        if (c.newValue == null) Sh.cmd("settings", "delete", c.target.ns.cli, c.target.key)
        else Sh.cmd("settings", "put", c.target.ns.cli, c.target.key, c.newValue)
    }

    /** Snapshot from current values (null = absent) -> what must be recorded before applying. */
    fun snapshot(current: (SettingKey) -> String?): List<AppliedSetting> =
        changes.map { AppliedSetting(it.target, current(it.target), it.newValue) }

    companion object {
        /** Commands that restore a recorded snapshot, newest change first. */
        fun restoreCommands(applied: List<AppliedSetting>): List<String> = applied.asReversed().map { a ->
            if (a.previous == null) Sh.cmd("settings", "delete", a.target.ns.cli, a.target.key)
            else Sh.cmd("settings", "put", a.target.ns.cli, a.target.key, a.previous)
        }

        /** `settings get` prints the literal string "null" for absent keys. */
        fun parseGet(output: String): String? = output.trim().let { if (it == "null" || it.isEmpty()) null else it }

        /** Serialize snapshot as simple lines "ns\tkey\tprev\tapplied" (\u0000 marks null). */
        fun encode(applied: List<AppliedSetting>): String = applied.joinToString("\n") {
            listOf(it.target.ns.name, it.target.key, it.previous ?: "\u0000", it.applied ?: "\u0000")
                .joinToString("\t") { s -> s.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n") }
        }

        fun decode(s: String): List<AppliedSetting> = s.lines().filter { it.isNotBlank() }.map { line ->
            val f = line.split("\t").map { it.replace("\\n", "\n").replace("\\t", "\t").replace("\\\\", "\\") }
            AppliedSetting(SettingKey(Namespace.valueOf(f[0]), f[1]),
                f[2].takeUnless { it == "\u0000" }, f[3].takeUnless { it == "\u0000" })
        }
    }
}
