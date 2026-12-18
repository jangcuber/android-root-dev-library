package dev.ardl.android.profile

import android.app.usage.UsageEvents
import android.app.usage.UsageStatsManager
import android.content.Context

/**
 * Foreground app detection without accessibility: UsageStatsManager events
 * (needs PACKAGE_USAGE_STATS: Settings ▸ Usage access, or
 * `adb shell appops set <pkg> GET_USAGE_STATS allow`). Poll every ~1 s while the screen is on.
 * Accessibility TYPE_WINDOW_STATE_CHANGED is faster but needs the a11y service (DarQ/KeyMapper approach).
 */
class ForegroundAppDetector(context: Context) {
    private val usm = context.getSystemService(UsageStatsManager::class.java)
    private var last: String? = null

    fun current(lookbackMs: Long = 10_000): String? {
        val now = System.currentTimeMillis()
        val events = usm.queryEvents(now - lookbackMs, now)
        val e = UsageEvents.Event()
        var pkg: String? = null
        while (events.hasNextEvent()) {
            events.getNextEvent(e)
            if (e.eventType == UsageEvents.Event.ACTIVITY_RESUMED) pkg = e.packageName
        }
        if (pkg != null) last = pkg
        return last
    }
}
