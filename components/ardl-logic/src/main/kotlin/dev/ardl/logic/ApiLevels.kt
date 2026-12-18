package dev.ardl.logic

/** Android release <-> API level, plus behaviour gates that commonly break root/system apps. */
object ApiLevels {
    val RELEASE_TO_API = linkedMapOf("8.0" to 26, "8.1" to 27, "9" to 28, "10" to 29, "11" to 30, "12" to 31,
        "12L" to 32, "13" to 33, "14" to 34, "15" to 35, "16" to 36, "17" to 37)

    fun api(release: String): Int? = RELEASE_TO_API[release] ?: release.toIntOrNull()?.let { RELEASE_TO_API["$it"] }
    fun release(api: Int): String? = RELEASE_TO_API.entries.firstOrNull { it.value == api }?.key

    /** Gates: SDK level where the behaviour starts. */
    const val RECEIVER_EXPORT_FLAG_REQUIRED = 33       // registerReceiver(..., RECEIVER_[NOT_]EXPORTED) for non-system broadcasts (enforced at target 34)
    const val NOTIFICATION_PERMISSION = 33              // POST_NOTIFICATIONS runtime permission
    const val FGS_TYPE_REQUIRED = 34                     // foregroundServiceType mandatory
    const val RESTRICTED_SETTINGS_SIDELOAD = 33          // sideloaded apps need "allow restricted settings" for a11y/notification listener
    const val HIDDEN_API_BLACKLIST = 28                  // non-SDK interface restrictions
    const val SCOPED_STORAGE = 30
    const val PACKAGE_VISIBILITY = 30                    // <queries> / QUERY_ALL_PACKAGES
    const val BLOCK_UNTRUSTED_TOUCHES = 31               // overlays with alpha > 0.8 block touches to other uids
    const val MIN_TARGET_SDK_INSTALL_BLOCK = 34          // apps targeting < 23 cannot be installed (bypass: pm install --bypass-low-target-sdk-block)
    const val TILE_START_ACTIVITY_PENDINGINTENT = 34     // TileService.startActivityAndCollapse(PendingIntent)
    const val BACKGROUND_ACTIVITY_START_STRICTER = 34
    const val EDGE_TO_EDGE_ENFORCED = 35

    fun check(api: Int): List<String> = buildList {
        if (api >= RECEIVER_EXPORT_FLAG_REQUIRED) add("registerReceiver needs RECEIVER_EXPORTED/NOT_EXPORTED")
        if (api >= NOTIFICATION_PERMISSION) add("request POST_NOTIFICATIONS at runtime")
        if (api >= FGS_TYPE_REQUIRED) add("declare foregroundServiceType + matching FOREGROUND_SERVICE_* permission")
        if (api >= RESTRICTED_SETTINGS_SIDELOAD) add("sideloaded a11y/notification-listener apps need 'Allow restricted settings'")
        if (api >= BLOCK_UNTRUSTED_TOUCHES) add("pass-through overlays must use alpha <= 0.8 or FLAG_NOT_TOUCHABLE")
        if (api >= TILE_START_ACTIVITY_PENDINGINTENT) add("TileService.startActivityAndCollapse requires a PendingIntent")
        if (api >= EDGE_TO_EDGE_ENFORCED) add("edge-to-edge is enforced for targetSdk >= 35")
    }
}
