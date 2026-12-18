package dev.ardl.template.xposedlegacy

import android.view.KeyEvent
import de.robv.android.xposed.IXposedHookLoadPackage
import de.robv.android.xposed.XC_MethodHook
import de.robv.android.xposed.XposedBridge
import de.robv.android.xposed.XposedHelpers
import de.robv.android.xposed.callbacks.XC_LoadPackage

/**
 * Legacy XposedBridge API (82) entry. Hooks PhoneWindowManager.interceptKeyBeforeQueueing in
 * system_server — the hook point used by GravityBox/KeyMapper-style screen-off key remapping
 * (see KB `aosp:*intercept-key*`, `gravitybox:*`). Here it only logs; to consume a key set
 * param.result = 0 (ACTION_PASS_TO_USER cleared) — do that only behind a user setting.
 *
 * Safety: every hook is wrapped so a signature change on a new Android version just logs.
 * Recovery: untick the module in LSPosed (or remove "system" from its scope) and reboot.
 */
class Entry : IXposedHookLoadPackage {
    override fun handleLoadPackage(lpparam: XC_LoadPackage.LoadPackageParam) {
        if (lpparam.packageName != "android" || lpparam.processName != "android") return
        runCatching {
            val pwm = XposedHelpers.findClass("com.android.server.policy.PhoneWindowManager", lpparam.classLoader)
            // hookAllMethods: the parameter list changed across Android versions (KeyEvent, int[, ...])
            XposedBridge.hookAllMethods(pwm, "interceptKeyBeforeQueueing", object : XC_MethodHook() {
                override fun beforeHookedMethod(param: MethodHookParam) {
                    val ev = param.args.firstOrNull { it is KeyEvent } as? KeyEvent ?: return
                    if (ev.keyCode == KeyEvent.KEYCODE_VOLUME_UP || ev.keyCode == KeyEvent.KEYCODE_VOLUME_DOWN) {
                        XposedBridge.log("ARDL: key ${KeyEvent.keyCodeToString(ev.keyCode)} action=${ev.action} repeat=${ev.repeatCount}")
                    }
                }
            })
        }.onFailure { XposedBridge.log("ARDL: hook failed: $it") }
    }
}
