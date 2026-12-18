package dev.ardl.android.tile

import android.service.quicksettings.Tile
import android.service.quicksettings.TileService

/**
 * Quick Settings toggle tile base (public API, API 24+). Subclass, then declare:
 * <service android:name=".MyTile" android:exported="true" android:icon="@drawable/ic_tile"
 *   android:label="@string/tile" android:permission="android.permission.BIND_QUICK_SETTINGS_TILE">
 *   <intent-filter><action android:name="android.service.quicksettings.action.QS_TILE"/></intent-filter>
 *   <meta-data android:name="android.service.quicksettings.TOGGLEABLE_TILE" android:value="true"/>
 * </service>
 * Pattern from AOSP TileService + Better-Internet-Tiles (KB `betterinternettiles:*`).
 */
abstract class ToggleTileService : TileService() {
    abstract fun isOn(): Boolean?               // null = unavailable
    abstract fun setOn(on: Boolean): Boolean    // returns success
    open val requiresUnlock: Boolean = false     // e.g. network toggles on the lockscreen

    override fun onStartListening() = refresh()

    override fun onClick() {
        val act = { val cur = isOn(); if (cur != null) setOn(!cur); refresh() }
        if (requiresUnlock && isLocked) unlockAndRun(act) else act()
    }

    protected fun refresh() {
        val t = qsTile ?: return
        t.state = when (isOn()) { true -> Tile.STATE_ACTIVE; false -> Tile.STATE_INACTIVE; null -> Tile.STATE_UNAVAILABLE }
        t.updateTile()
    }
}
