package dev.ardl.android.input

import android.accessibilityservice.AccessibilityService
import android.accessibilityservice.AccessibilityServiceInfo
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.util.Log
import android.view.KeyEvent
import android.view.accessibility.AccessibilityEvent
import dev.ardl.logic.KeyPressDetector

/**
 * Base accessibility service for hardware-key gestures (no root). Subclass, declare in the
 * manifest with android:canRequestFilterKeyEvents="true" and an accessibility-service XML
 * containing flagRequestFilterKeyEvents. Approach and limits documented in KB
 * `keymapper:*` features:
 *  - only delivered while the screen is on (screen-off needs root/Shizuku evdev or Xposed);
 *  - the event must be consumed on DOWN, so decide per key whether to [handles] it;
 *  - when consumed, the original action is lost unless re-injected (see ActionExecutor.injectKey).
 */
abstract class KeyGestureAccessibilityService : AccessibilityService() {
    private val main = Handler(Looper.getMainLooper())
    protected open val detector = KeyPressDetector()
    private val tickRunnable = Runnable { dispatch(detector.tick(SystemClock.uptimeMillis())); schedule() }

    /** Which key codes this service consumes. */
    abstract fun handles(keyCode: Int): Boolean
    abstract fun onGesture(g: KeyPressDetector.Gesture)

    override fun onServiceConnected() {
        serviceInfo = serviceInfo.apply { flags = flags or AccessibilityServiceInfo.FLAG_REQUEST_FILTER_KEY_EVENTS }
    }

    override fun onKeyEvent(event: KeyEvent): Boolean {
        if (!handles(event.keyCode)) return false
        if (Log.isLoggable(TAG, Log.DEBUG)) Log.d(TAG, "key ${event.action} code=${event.keyCode} rep=${event.repeatCount} t=${event.eventTime}")
        val g = when (event.action) {
            KeyEvent.ACTION_DOWN -> detector.onDown(event.keyCode, event.eventTime, event.repeatCount > 0)
            KeyEvent.ACTION_UP -> detector.onUp(event.keyCode, event.eventTime)
            else -> emptyList()
        }
        dispatch(g)
        schedule()
        return true
    }

    private fun dispatch(gs: List<KeyPressDetector.Gesture>) = gs.forEach {
        if (Log.isLoggable(TAG, Log.DEBUG)) Log.d(TAG, "gesture $it")
        onGesture(it)
    }

    companion object {
        /** Enable with `adb shell setprop log.tag.ArdlKeys DEBUG`. */
        const val TAG = "ArdlKeys"
    }

    private fun schedule() {
        main.removeCallbacks(tickRunnable)
        detector.nextDeadline()?.let { main.postAtTime(tickRunnable, it) }
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {}
    override fun onInterrupt() { detector.reset() }
}
