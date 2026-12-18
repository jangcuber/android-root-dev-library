package dev.ardl.android.events

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.os.BatteryManager
import dev.ardl.android.compat.Compat
import kotlinx.coroutines.channels.awaitClose
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.callbackFlow

/** System events as Flows. Only runtime-registered broadcasts (manifest ones are mostly blocked since API 26). */
sealed interface SysEvent {
    data object ScreenOn : SysEvent
    data object ScreenOff : SysEvent
    data object UserPresent : SysEvent
    data class Power(val plugged: Boolean) : SysEvent
    data class Battery(val levelPct: Int, val plugged: Int, val tempDeciC: Int) : SysEvent
    data class Package(val action: String, val pkg: String?, val replacing: Boolean) : SysEvent
    data class Raw(val action: String) : SysEvent
}

object SystemEvents {
    fun screenAndPower(context: Context): Flow<SysEvent> = receiverFlow(context, IntentFilter().apply {
        addAction(Intent.ACTION_SCREEN_ON); addAction(Intent.ACTION_SCREEN_OFF); addAction(Intent.ACTION_USER_PRESENT)
        addAction(Intent.ACTION_POWER_CONNECTED); addAction(Intent.ACTION_POWER_DISCONNECTED)
    }, exported = false) { i ->
        when (i.action) {
            Intent.ACTION_SCREEN_ON -> SysEvent.ScreenOn
            Intent.ACTION_SCREEN_OFF -> SysEvent.ScreenOff
            Intent.ACTION_USER_PRESENT -> SysEvent.UserPresent
            Intent.ACTION_POWER_CONNECTED -> SysEvent.Power(true)
            Intent.ACTION_POWER_DISCONNECTED -> SysEvent.Power(false)
            else -> SysEvent.Raw(i.action.orEmpty())
        }
    }

    fun battery(context: Context): Flow<SysEvent> =
        receiverFlow(context, IntentFilter(Intent.ACTION_BATTERY_CHANGED), exported = false) { i ->
            val level = i.getIntExtra(BatteryManager.EXTRA_LEVEL, -1)
            val scale = i.getIntExtra(BatteryManager.EXTRA_SCALE, 100).coerceAtLeast(1)
            SysEvent.Battery(level * 100 / scale, i.getIntExtra(BatteryManager.EXTRA_PLUGGED, 0),
                i.getIntExtra(BatteryManager.EXTRA_TEMPERATURE, 0))
        }

    /** Needs QUERY_ALL_PACKAGES or <queries> on API 30+ to see every package. */
    fun packages(context: Context): Flow<SysEvent> = receiverFlow(context, IntentFilter().apply {
        addAction(Intent.ACTION_PACKAGE_ADDED); addAction(Intent.ACTION_PACKAGE_REMOVED)
        addAction(Intent.ACTION_PACKAGE_REPLACED); addAction(Intent.ACTION_PACKAGE_CHANGED); addDataScheme("package")
    }, exported = true) { i ->
        SysEvent.Package(i.action.orEmpty(), i.data?.schemeSpecificPart, i.getBooleanExtra(Intent.EXTRA_REPLACING, false))
    }

    fun receiverFlow(context: Context, filter: IntentFilter, exported: Boolean, map: (Intent) -> SysEvent): Flow<SysEvent> =
        callbackFlow {
            val r = object : BroadcastReceiver() {
                override fun onReceive(c: Context, intent: Intent) { trySend(map(intent)) }
            }
            Compat.registerReceiver(context, r, filter, exported)
            awaitClose { runCatching { context.unregisterReceiver(r) } }
        }
}
