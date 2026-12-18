package dev.ardl.android.shell

import com.topjohnwu.superuser.Shell
import dev.ardl.logic.CommandRunner
import dev.ardl.logic.Privilege
import dev.ardl.logic.ShellResult

/**
 * Root command runner on top of libsu (Apache-2.0, topjohnwu/libsu — see KB `libsu:*`).
 * Call [init] once (Application.onCreate) before first use. Never call [run] on the
 * main thread: the first call may block while the su prompt (Magisk/KSU/APatch) is shown.
 */
object RootShell : CommandRunner {
    override val privilege = Privilege.ROOT

    fun init(timeoutSec: Long = 10, debug: Boolean = false) {
        Shell.enableVerboseLogging = debug
        Shell.setDefaultBuilder(Shell.Builder.create().setFlags(Shell.FLAG_MOUNT_MASTER).setTimeout(timeoutSec))
    }

    /** true only if a root shell is already/now granted (may trigger the su prompt). */
    fun isGranted(): Boolean = Shell.getShell().isRoot

    /** Non-blocking: null = shell not created yet. */
    fun cachedGranted(): Boolean? = Shell.isAppGrantedRoot()

    /**
     * Runs as root or not at all. libsu silently falls back to a non-root `sh` when su is
     * missing or denied (found on the API-36 emulator, see TEST_REPORT.md), so this checks the
     * shell first and returns code [NO_ROOT] instead of running commands with the app's uid.
     */
    override fun run(vararg commands: String): ShellResult {
        if (!Shell.getShell().isRoot) return ShellResult(NO_ROOT, emptyList(), listOf("root not available or denied"))
        val r = Shell.cmd(*commands).exec()
        return ShellResult(r.code, r.out, r.err)
    }

    /** Exit code returned when no root shell could be obtained. */
    const val NO_ROOT = 126
}
