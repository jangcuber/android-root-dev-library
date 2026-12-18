package dev.ardl.android.shell

import android.os.Process
import kotlin.system.exitProcess

/**
 * Runs in a separate process started by Shizuku with shell (2000) or root (0) uid.
 * Must have a public no-arg constructor (or one taking Context on Shizuku >= 13).
 */
class ShellUserService : IShellService.Stub() {
    override fun exec(commands: Array<out String>, out: MutableList<String>, err: MutableList<String>): Int {
        val p = ProcessBuilder("sh").redirectErrorStream(false).start()
        p.outputStream.bufferedWriter().use { w ->
            commands.forEach { w.write(it); w.write("\n") }
            w.write("exit\n")
        }
        val stdout = Thread { p.inputStream.bufferedReader().forEachLine { out.add(it) } }.apply { start() }
        p.errorStream.bufferedReader().forEachLine { err.add(it) }
        stdout.join()
        return p.waitFor()
    }

    override fun destroy() {
        exitProcess(0)
    }

    @Suppress("unused") fun uid() = Process.myUid()
}
