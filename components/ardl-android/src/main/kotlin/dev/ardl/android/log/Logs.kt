package dev.ardl.android.log

import android.content.Context
import android.util.Log
import dev.ardl.logic.RingLog
import java.io.File

/** Logcat + local rotating file (filesDir/logs). Nothing leaves the device. */
object Logs {
    @Volatile private var ring: RingLog? = null
    fun init(context: Context) { ring = RingLog(File(context.filesDir, "logs")) }
    fun i(tag: String, msg: String) { Log.i(tag, msg); ring?.i(tag, msg) }
    fun w(tag: String, msg: String, t: Throwable? = null) { Log.w(tag, msg, t); ring?.w(tag, msg, t) }
    fun e(tag: String, msg: String, t: Throwable? = null) { Log.e(tag, msg, t); ring?.e(tag, msg, t) }
    fun export(): List<String> = ring?.tail(1000).orEmpty()
}
