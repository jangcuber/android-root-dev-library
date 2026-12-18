package dev.ardl.logic

/**
 * Per-app system profile resolution: when the foreground app changes, compute the
 * setting changes to apply and what to restore — without ever losing the user's
 * original (global) value. Used with SettingsPlan for the actual writes.
 */
data class AppProfile(val id: String, val packages: Set<String>, val settings: Map<SettingKey, String?>,
                      val priority: Int = 0)

class ProfileResolver(private val profiles: List<AppProfile>) {
    fun profileFor(pkg: String?): AppProfile? =
        if (pkg == null) null else profiles.filter { pkg in it.packages || "*" in it.packages }
            .maxByOrNull { it.priority }

    /**
     * @param baseline user's original values captured before any profile was applied
     * @return target values for every key touched by the previous or the next profile
     */
    fun transition(previous: AppProfile?, next: AppProfile?, baseline: Map<SettingKey, String?>): List<SettingChange> {
        if (previous?.id == next?.id) return emptyList()
        val keys = LinkedHashSet<SettingKey>()
        previous?.settings?.keys?.let(keys::addAll)
        next?.settings?.keys?.let(keys::addAll)
        return keys.map { k ->
            val v = if (next != null && k in next.settings) next.settings[k] else baseline[k]
            SettingChange(k, v)
        }
    }
}
