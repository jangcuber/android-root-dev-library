package dev.ardl.template.automation

import dev.ardl.logic.AppProfile
import dev.ardl.logic.Namespace
import dev.ardl.logic.SettingKey

/** Example profiles — replace with a UI/JSON store. Keys must exist on the target ROM. */
object Profiles {
    private val brightnessMode = SettingKey(Namespace.SYSTEM, "screen_brightness_mode")
    private val brightness = SettingKey(Namespace.SYSTEM, "screen_brightness")
    private val anim = SettingKey(Namespace.GLOBAL, "animator_duration_scale")
    private val stayOn = SettingKey(Namespace.GLOBAL, "stay_on_while_plugged_in")

    val all = listOf(
        AppProfile("video", setOf("com.google.android.youtube", "org.videolan.vlc"),
            mapOf(brightnessMode to "0", brightness to "200"), priority = 1),
        AppProfile("game", setOf("com.example.game"), mapOf(anim to "0", stayOn to "7"), priority = 2),
    )
    val touchedKeys = all.flatMap { it.settings.keys }.toSet()
}
