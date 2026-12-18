package dev.ardl.android.recovery

import android.content.Context
import dev.ardl.android.settings.SettingsManager
import dev.ardl.logic.CrashLoopGuard

/**
 * App-level safe mode: install [install] in Application.onCreate. After 3 crashes within
 * a minute, [isSafeMode] turns true; the app should then skip auto-applying anything and
 * [SettingsManager.restoreAll]. For Magisk/KSU modules the equivalent lever is creating
 * /data/adb/modules/<id>/disable (see EnvironmentParser.disableFlag).
 */
object SafeMode {
    private lateinit var guard: CrashLoopGuard

    fun install(context: Context, onTrip: (() -> Unit)? = null) {
        val prefs = context.getSharedPreferences("ardl_safemode", Context.MODE_PRIVATE)
        guard = CrashLoopGuard(object : CrashLoopGuard.Store {
            override fun read() = prefs.getString("crashes", null)
            override fun write(value: String) { prefs.edit().putString("crashes", value).commit() }
        })
        val prev = Thread.getDefaultUncaughtExceptionHandler()
        Thread.setDefaultUncaughtExceptionHandler { t, e ->
            runCatching { guard.recordCrash(System.currentTimeMillis()) }
            prev?.uncaughtException(t, e)
        }
        if (isSafeMode()) onTrip?.invoke()
    }

    fun isSafeMode() = ::guard.isInitialized && guard.isTripped(System.currentTimeMillis())
    fun enter() = guard.trip()
    fun exit() = guard.reset()
}
