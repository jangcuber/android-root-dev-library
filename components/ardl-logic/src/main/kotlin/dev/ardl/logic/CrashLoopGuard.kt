package dev.ardl.logic

/**
 * Crash/boot-loop guard. Record a start at process launch and a crash from an
 * uncaught-exception handler; when [maxCrashes] happen within [windowMs] the guard
 * trips and callers must skip risky work (hooks, auto-applied settings) until reset.
 * Storage is abstract so the same logic serves SharedPreferences, a module's
 * /data/adb/modules/<id>/ file or an Xposed remote preference.
 */
class CrashLoopGuard(
    private val store: Store,
    private val maxCrashes: Int = 3,
    private val windowMs: Long = 60_000,
) {
    interface Store {
        fun read(): String?
        fun write(value: String)
    }

    private fun load(): MutableList<Long> =
        store.read()?.split(",")?.mapNotNull { it.toLongOrNull() }?.toMutableList() ?: mutableListOf()

    fun recordCrash(nowMs: Long) {
        val list = load().filter { nowMs - it <= windowMs }.toMutableList()
        list += nowMs
        store.write(list.takeLast(maxCrashes * 2).joinToString(","))
    }

    fun isTripped(nowMs: Long): Boolean = load().count { nowMs - it <= windowMs } >= maxCrashes ||
        store.read()?.startsWith("TRIPPED") == true

    /** Latch the safe mode explicitly (e.g. user pressed volume-down during boot). */
    fun trip() = store.write("TRIPPED")
    fun reset() = store.write("")
}
