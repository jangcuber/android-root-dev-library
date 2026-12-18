package dev.ardl.template.xposedmodern

import android.app.Application
import io.github.libxposed.service.XposedService
import io.github.libxposed.service.XposedServiceHelper

/** Module app side: receives the framework service to edit remote prefs / scope. */
class App : Application(), XposedServiceHelper.OnServiceListener {
    companion object {
        @Volatile var service: XposedService? = null; private set
        /** UI callbacks for bind/death (called on the binder thread). */
        val listeners = java.util.concurrent.CopyOnWriteArrayList<() -> Unit>()
    }

    override fun onCreate() {
        super.onCreate()
        XposedServiceHelper.registerListener(this)
    }

    override fun onServiceBind(service: XposedService) {
        App.service = service
        // write the default only once — never overwrite the user's choice on every bind
        val prefs = service.getRemotePreferences("settings")
        if (!prefs.contains("log_keys")) prefs.edit().putBoolean("log_keys", true).apply()
        listeners.forEach { it() }
    }

    override fun onServiceDied(service: XposedService) { App.service = null; listeners.forEach { it() } }
}
