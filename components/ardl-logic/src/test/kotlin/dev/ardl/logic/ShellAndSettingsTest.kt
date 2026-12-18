package dev.ardl.logic

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNull
import kotlin.test.assertTrue

class ShellAndSettingsTest {
    @Test fun quoting() {
        assertEquals("abc", Sh.q("abc"))
        assertEquals("'a b'", Sh.q("a b"))
        assertEquals("'it'\\''s'", Sh.q("it's"))
        assertEquals("''", Sh.q(""))
        assertEquals("'\$(reboot)'", Sh.q("\$(reboot)"))
        assertEquals("settings put global 'x' 'a;b'".replace("'x'", "x"), Sh.cmd("settings", "put", "global", "x", "a;b"))
    }

    @Test fun getprop() {
        val m = Sh.parseGetprop(listOf("[ro.build.version.sdk]: [34]", "[ro.product.brand]: [google]", "garbage"))
        assertEquals("34", m["ro.build.version.sdk"]); assertEquals(2, m.size)
    }

    @Test fun validators() {
        assertTrue(Sh.isPackageName("com.android.systemui"))
        assertFalse(Sh.isPackageName("com.x;reboot"))
        assertTrue(Sh.isSafeNode("/sys/class/power_supply/battery/charge_control_limit"))
        assertFalse(Sh.isSafeNode("/sys/../data/x"))
        assertFalse(Sh.isSafeNode("/data/local/tmp/x"))
    }

    @Test fun settingsRoundTrip() {
        val k1 = SettingKey(Namespace.SYSTEM, "screen_brightness")
        val k2 = SettingKey(Namespace.GLOBAL, "window_animation_scale")
        val plan = SettingsPlan(listOf(SettingChange(k1, "50"), SettingChange(k2, "0.5")))
        assertEquals(listOf("settings put system screen_brightness 50", "settings put global window_animation_scale 0.5"),
            plan.applyCommands())
        val snap = plan.snapshot { if (it == k1) "120" else null }
        assertEquals(listOf("settings delete global window_animation_scale", "settings put system screen_brightness 120"),
            SettingsPlan.restoreCommands(snap))
        assertEquals(snap, SettingsPlan.decode(SettingsPlan.encode(snap)))
        assertNull(SettingsPlan.parseGet("null\n"))
    }

    @Test(expected = IllegalArgumentException::class) fun rejectsUnsafeKey() {
        SettingKey(Namespace.SECURE, "x; reboot")
    }
}
