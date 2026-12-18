package dev.ardl.logic

/** Result of a shell command, independent of how it was executed (su, Shizuku, adb). */
data class ShellResult(val code: Int, val out: List<String>, val err: List<String> = emptyList()) {
    val isSuccess get() = code == 0
    val text get() = out.joinToString("\n")
}

/** Abstraction implemented by RootShell (libsu), ShizukuShell (UserService) and test fakes. */
interface CommandRunner {
    val privilege: Privilege
    fun run(vararg commands: String): ShellResult
}

enum class Privilege(val rank: Int) { NONE(0), ADB(1), SHIZUKU_ADB(1), SHIZUKU_ROOT(2), ROOT(2) }

object Sh {
    private val SAFE = Regex("^[A-Za-z0-9_./:=@%+,-]+$")

    /** POSIX-shell quote one argument (single quotes, embedded quotes escaped). */
    fun q(arg: String): String = if (arg.isNotEmpty() && SAFE.matches(arg)) arg
    else "'" + arg.replace("'", "'\\''") + "'"

    fun cmd(vararg parts: String): String = parts.joinToString(" ") { q(it) }

    /** Parse `getprop` output lines: "[ro.build.version.sdk]: [34]". */
    fun parseGetprop(lines: List<String>): Map<String, String> {
        val rx = Regex("""^\[([^\]]+)]:\s*\[(.*)]$""")
        return lines.mapNotNull { rx.matchEntire(it.trim())?.destructured }
            .associate { (k, v) -> k to v }
    }

    /** Validate an Android package name before interpolating it into commands. */
    fun isPackageName(s: String) = Regex("^[A-Za-z][A-Za-z0-9_]*(\\.[A-Za-z0-9_]+)+$").matches(s)

    /** Validate a sysfs/procfs node path (no shell metacharacters, absolute). */
    fun isSafeNode(path: String) = (path.startsWith("/sys/") || path.startsWith("/proc/")) &&
        !path.contains("..") && SAFE.matches(path)
}
