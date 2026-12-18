package dev.ardl.logic

import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/** Small local file logger with size-based rotation (no network, no PII by default). */
class RingLog(private val dir: File, private val name: String = "ardl", private val maxBytes: Long = 256 * 1024,
              private val keep: Int = 3, private val clock: () -> Long = System::currentTimeMillis) {
    private val fmt = SimpleDateFormat("yyyy-MM-dd HH:mm:ss.SSS", Locale.US)
    private fun file(i: Int) = File(dir, if (i == 0) "$name.log" else "$name.$i.log")

    @Synchronized
    fun log(level: Char, tag: String, msg: String, t: Throwable? = null) {
        dir.mkdirs()
        val f = file(0)
        if (f.length() > maxBytes) rotate()
        val line = buildString {
            append(fmt.format(Date(clock()))).append(' ').append(level).append('/').append(tag).append(": ").append(msg)
            if (t != null) append('\n').append(t.stackTraceToString())
            append('\n')
        }
        f.appendText(line)
    }

    private fun rotate() {
        file(keep - 1).delete()
        for (i in keep - 2 downTo 0) file(i).takeIf { it.exists() }?.renameTo(file(i + 1))
    }

    fun i(tag: String, msg: String) = log('I', tag, msg)
    fun w(tag: String, msg: String, t: Throwable? = null) = log('W', tag, msg, t)
    fun e(tag: String, msg: String, t: Throwable? = null) = log('E', tag, msg, t)
    fun files(): List<File> = (0 until keep).map(::file).filter { it.exists() }
    fun tail(lines: Int = 200): List<String> = files().reversed().flatMap { it.readLines() }.takeLast(lines)
}
