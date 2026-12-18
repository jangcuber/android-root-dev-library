package dev.ardl.logic

import java.io.File
import java.nio.file.Files
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertNotNull
import kotlin.test.assertNull
import kotlin.test.assertTrue

class EnvironmentAndProfilesTest {
    @Test fun rootManagers() {
        assertEquals(RootManager.MAGISK, EnvironmentParser.rootManager("27.0:MAGISKSU"))
        assertEquals(RootManager.KERNELSU, EnvironmentParser.rootManager("1.0.5:KernelSU"))
        assertEquals(RootManager.KERNELSU, EnvironmentParser.rootManager(null, setOf("/data/adb/ksud")))
        assertEquals(RootManager.APATCH, EnvironmentParser.rootManager("10763:APatch"))
        assertEquals(RootManager.NONE, EnvironmentParser.rootManager(null))
        assertEquals("/data/adb/modules/foo/disable", EnvironmentParser.disableFlag("foo"))
    }

    @Test fun roms() {
        assertEquals(Vendor.SAMSUNG, EnvironmentParser.rom(mapOf("ro.build.version.oneui" to "60101")).vendor)
        assertEquals("6.1.1", EnvironmentParser.oneUi("60101"))
        assertEquals("7.0", EnvironmentParser.oneUi("70000"))
        assertEquals("HyperOS", EnvironmentParser.rom(mapOf("ro.mi.os.version.name" to "OS2.0")).romName)
        assertEquals(Vendor.ONEPLUS, EnvironmentParser.rom(mapOf("ro.build.version.oplusrom" to "V15.0",
            "ro.product.brand" to "OnePlus")).vendor)
        assertEquals(Vendor.LINEAGE, EnvironmentParser.rom(mapOf("ro.lineage.version" to "22.2", "ro.product.brand" to "google")).vendor)
        assertEquals(Vendor.GOOGLE, EnvironmentParser.rom(mapOf("ro.product.brand" to "google")).vendor)
    }

    @Test fun crashGuard() {
        var v: String? = null
        val g = CrashLoopGuard(object : CrashLoopGuard.Store {
            override fun read() = v
            override fun write(value: String) { v = value }
        }, maxCrashes = 3, windowMs = 1000)
        g.recordCrash(0); g.recordCrash(100)
        assertFalse(g.isTripped(200))
        g.recordCrash(5000)
        assertFalse(g.isTripped(5000), "old crashes fall out of the window")
        g.recordCrash(5100); g.recordCrash(5200)
        assertTrue(g.isTripped(5200))
        g.reset(); assertFalse(g.isTripped(5300))
        g.trip(); assertTrue(g.isTripped(99999))
    }

    @Test fun ringLogRotates() {
        val dir = Files.createTempDirectory("ringlog").toFile()
        val log = RingLog(dir, maxBytes = 200, keep = 2, clock = { 0L })
        repeat(30) { log.i("T", "line $it ".repeat(3)) }
        assertEquals(2, log.files().size)
        assertTrue(log.tail(1).single().contains("line 29"))
        dir.deleteRecursively()
    }

    @Test fun swipe() {
        val s = SwipeClassifier.classify(listOf(SwipeClassifier.Point(5f, 500f, 0), SwipeClassifier.Point(400f, 520f, 200)),
            1080f, 2400f)
        assertNotNull(s)
        assertEquals(SwipeClassifier.Dir.RIGHT, s.dir); assertEquals(SwipeClassifier.Edge.LEFT, s.edge)
        assertTrue(s.isLong)
        assertNull(SwipeClassifier.classify(listOf(SwipeClassifier.Point(0f, 0f, 0), SwipeClassifier.Point(10f, 10f, 5)), 1080f, 2400f))
    }

    @Test fun profilesRestoreBaseline() {
        val dark = SettingKey(Namespace.SECURE, "ui_night_mode")
        val bright = SettingKey(Namespace.SYSTEM, "screen_brightness")
        val game = AppProfile("game", setOf("com.game"), mapOf(bright to "255"))
        val reader = AppProfile("reader", setOf("com.reader"), mapOf(dark to "2", bright to "60"))
        val r = ProfileResolver(listOf(game, reader))
        val baseline = mapOf(bright to "120", dark to null)
        assertEquals(listOf(SettingChange(bright, "255")), r.transition(null, r.profileFor("com.game"), baseline))
        val toReader = r.transition(game, reader, baseline)
        assertEquals(setOf(SettingChange(bright, "60"), SettingChange(dark, "2")), toReader.toSet())
        val home = r.transition(reader, r.profileFor("com.launcher"), baseline)
        assertEquals(setOf(SettingChange(dark, null), SettingChange(bright, "120")), home.toSet())
        assertTrue(r.transition(game, game, baseline).isEmpty())
    }

    @Test fun apiLevels() {
        assertEquals(34, ApiLevels.api("14")); assertEquals("15", ApiLevels.release(35))
        assertTrue(ApiLevels.check(34).any { it.contains("foregroundServiceType") })
        assertFalse(ApiLevels.check(30).any { it.contains("foregroundServiceType") })
    }
}
