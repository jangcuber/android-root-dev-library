package dev.ardl.template.root

import android.app.Application
import dev.ardl.android.log.Logs
import dev.ardl.android.recovery.SafeMode
import dev.ardl.android.settings.SettingsManager
import dev.ardl.android.shell.RootShell

class App : Application() {
    override fun onCreate() {
        super.onCreate()
        Logs.init(this)
        RootShell.init(timeoutSec = 10, debug = BuildConfigFlags.DEBUG)
        // 3 crashes in 60 s -> undo every journaled settings change and stop auto-applying.
        SafeMode.install(this) {
            Logs.w("App", "safe mode: restoring settings")
            Thread { runCatching { SettingsManager(this, RootShell).restoreAll() } }.start()
        }
    }
}

object BuildConfigFlags { const val DEBUG = false }
