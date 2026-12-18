package dev.ardl.android.overlay

import android.content.Context
import android.graphics.PixelFormat
import android.provider.Settings
import android.view.Gravity
import android.view.View
import android.view.WindowManager

/**
 * Floating overlay window. Requires SYSTEM_ALERT_WINDOW ("Display over other apps").
 * From an AccessibilityService pass [accessibility]=true to use TYPE_ACCESSIBILITY_OVERLAY
 * (no extra permission, can draw over the lockscreen/status bar — LockscreenWidgets approach).
 * API 31+: touch pass-through overlays must be FLAG_NOT_TOUCHABLE or alpha <= 0.8.
 */
class OverlayController(private val context: Context, private val accessibility: Boolean = false) {
    private val wm = context.getSystemService(WindowManager::class.java)
    private var view: View? = null

    fun canDraw() = accessibility || Settings.canDrawOverlays(context)

    fun params(width: Int = WindowManager.LayoutParams.WRAP_CONTENT, height: Int = WindowManager.LayoutParams.WRAP_CONTENT,
               touchable: Boolean = true, gravity: Int = Gravity.TOP or Gravity.START) =
        WindowManager.LayoutParams(width, height,
            if (accessibility) WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY
            else WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN or
                (if (touchable) 0 else WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE),
            PixelFormat.TRANSLUCENT).apply { this.gravity = gravity }

    fun show(v: View, p: WindowManager.LayoutParams = params()) {
        check(canDraw()) { "overlay permission missing" }
        hide(); wm.addView(v, p); view = v
    }

    fun move(x: Int, y: Int) {
        val v = view ?: return
        (v.layoutParams as WindowManager.LayoutParams).let { it.x = x; it.y = y; wm.updateViewLayout(v, it) }
    }

    fun hide() { view?.let { runCatching { wm.removeView(it) } }; view = null }
}
