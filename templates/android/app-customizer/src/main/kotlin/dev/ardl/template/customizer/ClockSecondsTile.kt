package dev.ardl.template.customizer

import android.provider.Settings
import dev.ardl.android.tile.ToggleTileService

/**
 * Toggles seconds in the status-bar clock (AOSP/Pixel key `clock_seconds` in Settings.Secure).
 * Requires: adb shell pm grant <pkg> android.permission.WRITE_SECURE_SETTINGS
 * Vendor note: One UI / HyperOS use their own clock settings; see KB vendor features.
 * Recovery: adb shell settings delete secure clock_seconds
 */
class ClockSecondsTile : ToggleTileService() {
    override fun isOn(): Boolean? = Settings.Secure.getInt(contentResolver, "clock_seconds", 0) == 1
    override fun setOn(on: Boolean): Boolean = runCatching {
        Settings.Secure.putInt(contentResolver, "clock_seconds", if (on) 1 else 0)
    }.getOrDefault(false)
}
