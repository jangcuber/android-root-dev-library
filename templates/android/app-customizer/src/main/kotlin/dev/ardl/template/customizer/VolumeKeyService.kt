package dev.ardl.template.customizer

import android.view.KeyEvent
import dev.ardl.android.action.Action
import dev.ardl.android.action.ActionExecutor
import dev.ardl.android.input.KeyGestureAccessibilityService
import dev.ardl.android.shell.AppShell
import dev.ardl.logic.KeyPressDetector
import dev.ardl.logic.KeyPressDetector.Kind

/**
 * Volume-up long-press -> flashlight; short press keeps its normal function.
 * No root. Screen must be on (accessibility limitation; see KB keymapper features for
 * screen-off alternatives via root/Shizuku evdev or Xposed).
 */
class VolumeKeyService : KeyGestureAccessibilityService() {
    override val detector = KeyPressDetector(longPressMs = 450)
    private val actions by lazy { ActionExecutor(this, { AppShell }, { this }) }

    override fun handles(keyCode: Int) = keyCode == KeyEvent.KEYCODE_VOLUME_UP

    override fun onGesture(g: KeyPressDetector.Gesture) {
        when (g.kind) {
            Kind.LONG_PRESS -> android.util.Log.d(TAG, "torch: ${actions.execute(Action.ToggleTorch)}")
            // we consumed the key, so re-create the normal behaviour for a short press
            Kind.CLICK -> android.util.Log.d(TAG, "volume: " + actions.execute(Action.AdjustVolume(
                android.media.AudioManager.STREAM_MUSIC, android.media.AudioManager.ADJUST_RAISE)))
            else -> Unit
        }
    }
}
