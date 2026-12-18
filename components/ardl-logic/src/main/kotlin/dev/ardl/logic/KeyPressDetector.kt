package dev.ardl.logic

/**
 * Platform-independent hardware-key gesture detector (click / long-press / double-click).
 *
 * Feed it raw DOWN/UP events with monotonic timestamps (KeyEvent.getEventTime() or
 * SystemClock.uptimeMillis()) and call [tick] periodically (or schedule a callback at
 * [nextDeadline]). It is the same state machine shape KeyMapper and GravityBox use
 * (see KB features `keymapper:*longpress*`, `gravitybox:*key*`), re-implemented here.
 *
 * Works for an AccessibilityService.onKeyEvent, an Xposed hook of
 * PhoneWindowManager.interceptKeyBeforeQueueing, or `getevent` lines read through root.
 */
class KeyPressDetector(
    private val longPressMs: Long = 500,
    private val doubleClickMs: Long = 300,
    /** keys for which double-click detection is enabled (others report clicks immediately) */
    private val doubleClickKeys: Set<Int> = emptySet(),
) {
    enum class Kind { CLICK, DOUBLE_CLICK, LONG_PRESS, LONG_PRESS_RELEASED }
    data class Gesture(val keyCode: Int, val kind: Kind, val timeMs: Long)

    private class KeyState(
        var downAt: Long = -1,
        var longFired: Boolean = false,
        var pendingClickUpAt: Long = -1,   // first click waiting for a possible second
        var secondDown: Boolean = false,
    )

    private val states = HashMap<Int, KeyState>()

    /** @return gestures resolved by this event (usually empty on DOWN). */
    fun onDown(keyCode: Int, timeMs: Long, isRepeat: Boolean = false): List<Gesture> {
        if (isRepeat) return tick(timeMs)
        val s = states.getOrPut(keyCode) { KeyState() }
        s.secondDown = s.pendingClickUpAt >= 0 && timeMs - s.pendingClickUpAt <= doubleClickMs
        if (!s.secondDown && s.pendingClickUpAt >= 0) {
            // window expired without tick: flush the pending single click first
            s.pendingClickUpAt = -1
            s.downAt = timeMs; s.longFired = false
            return listOf(Gesture(keyCode, Kind.CLICK, timeMs))
        }
        s.downAt = timeMs
        s.longFired = false
        return emptyList()
    }

    fun onUp(keyCode: Int, timeMs: Long): List<Gesture> {
        val s = states[keyCode] ?: return emptyList()
        if (s.downAt < 0) return emptyList()
        val out = ArrayList<Gesture>(1)
        when {
            s.longFired -> out += Gesture(keyCode, Kind.LONG_PRESS_RELEASED, timeMs)
            timeMs - s.downAt >= longPressMs -> {
                // tick() was not called in time; still report the long press
                out += Gesture(keyCode, Kind.LONG_PRESS, s.downAt + longPressMs)
                out += Gesture(keyCode, Kind.LONG_PRESS_RELEASED, timeMs)
            }
            s.secondDown -> {
                out += Gesture(keyCode, Kind.DOUBLE_CLICK, timeMs)
                s.pendingClickUpAt = -1
                s.secondDown = false
            }
            keyCode in doubleClickKeys -> s.pendingClickUpAt = timeMs
            else -> out += Gesture(keyCode, Kind.CLICK, timeMs)
        }
        s.downAt = -1
        s.longFired = false
        return out
    }

    /** Resolve time-based gestures (long-press while held, single click after double window). */
    fun tick(nowMs: Long): List<Gesture> {
        val out = ArrayList<Gesture>()
        for ((code, s) in states) {
            if (s.downAt >= 0 && !s.longFired && !s.secondDown && nowMs - s.downAt >= longPressMs) {
                s.longFired = true
                out += Gesture(code, Kind.LONG_PRESS, nowMs)
            }
            if (s.downAt < 0 && s.pendingClickUpAt >= 0 && nowMs - s.pendingClickUpAt > doubleClickMs) {
                s.pendingClickUpAt = -1
                out += Gesture(code, Kind.CLICK, nowMs)
            }
        }
        return out
    }

    /** Earliest time at which [tick] could produce a gesture, or null. */
    fun nextDeadline(): Long? = states.values.mapNotNull { s ->
        when {
            s.downAt >= 0 && !s.longFired && !s.secondDown -> s.downAt + longPressMs
            s.downAt < 0 && s.pendingClickUpAt >= 0 -> s.pendingClickUpAt + doubleClickMs + 1
            else -> null
        }
    }.minOrNull()

    fun isHeld(keyCode: Int) = (states[keyCode]?.downAt ?: -1) >= 0
    fun reset() = states.clear()
}
