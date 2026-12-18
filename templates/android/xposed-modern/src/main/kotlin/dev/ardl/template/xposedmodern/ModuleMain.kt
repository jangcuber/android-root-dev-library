package dev.ardl.template.xposedmodern

import android.util.Log
import android.view.KeyEvent
import io.github.libxposed.api.XposedModule
import io.github.libxposed.api.XposedModuleInterface.ModuleLoadedParam
import io.github.libxposed.api.XposedModuleInterface.SystemServerStartingParam

/**
 * Modern Xposed API (libxposed 102, Apache-2.0) module — structure follows libxposed/example.
 * Declared in META-INF/xposed/java_init.list; scope in scope.list ("system" = system_server).
 * Settings from the module app are read with getRemotePreferences("settings").
 * Read the value on every use (as below), not once: the SharedPreferences is updated in place when
 * the module app edits it. Known framework bug: on Vector <= 2.2 a system_server hook never gets
 * those updates and keeps the boot value until reboot (JingMatrix/Vector#1083, PR #1109; reproduced
 * on the ARDL emulator 2026-12-18 — app-process scopes do update live).
 */
class ModuleMain : XposedModule() {
    companion object { const val TAG = "ARDL" }

    override fun onModuleLoaded(param: ModuleLoadedParam) {
        log(Log.INFO, TAG, "loaded in ${param.processName}; framework $frameworkName API $apiVersion")
    }

    override fun onSystemServerStarting(param: SystemServerStartingParam) {
        runCatching {
            val pwm = param.classLoader.loadClass("com.android.server.policy.PhoneWindowManager")
            val prefs = getRemotePreferences("settings")
            pwm.declaredMethods.filter { it.name == "interceptKeyBeforeQueueing" }.forEach { m ->
                hook(m).intercept { chain ->
                    val ev = chain.args.firstOrNull { it is KeyEvent } as? KeyEvent
                    if (ev != null && prefs.getBoolean("log_keys", true) &&
                        (ev.keyCode == KeyEvent.KEYCODE_VOLUME_UP || ev.keyCode == KeyEvent.KEYCODE_VOLUME_DOWN)) {
                        log(Log.INFO, TAG, "key ${KeyEvent.keyCodeToString(ev.keyCode)} action=${ev.action}")
                    }
                    chain.proceed()
                }
            }
        }.onFailure { log(Log.ERROR, TAG, "hook failed", it) }
    }
}
