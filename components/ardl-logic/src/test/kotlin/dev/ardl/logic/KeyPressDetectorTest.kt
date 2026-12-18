package dev.ardl.logic

import dev.ardl.logic.KeyPressDetector.Kind
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class KeyPressDetectorTest {
    private val VOL_UP = 24

    @Test fun shortPressIsClick() {
        val d = KeyPressDetector()
        assertTrue(d.onDown(VOL_UP, 0).isEmpty())
        assertEquals(listOf(Kind.CLICK), d.onUp(VOL_UP, 100).map { it.kind })
    }

    @Test fun longPressFiresWhileHeldThenRelease() {
        val d = KeyPressDetector(longPressMs = 500)
        d.onDown(VOL_UP, 0)
        assertTrue(d.tick(499).isEmpty())
        assertEquals(listOf(Kind.LONG_PRESS), d.tick(500).map { it.kind })
        assertTrue(d.tick(800).isEmpty(), "long press must fire once")
        assertEquals(listOf(Kind.LONG_PRESS_RELEASED), d.onUp(VOL_UP, 900).map { it.kind })
    }

    @Test fun longPressDetectedOnUpWithoutTick() {
        val d = KeyPressDetector(longPressMs = 500)
        d.onDown(VOL_UP, 0)
        assertEquals(listOf(Kind.LONG_PRESS, Kind.LONG_PRESS_RELEASED), d.onUp(VOL_UP, 700).map { it.kind })
    }

    @Test fun doubleClick() {
        val d = KeyPressDetector(doubleClickMs = 300, doubleClickKeys = setOf(VOL_UP))
        d.onDown(VOL_UP, 0); assertTrue(d.onUp(VOL_UP, 80).isEmpty(), "first click is deferred")
        d.onDown(VOL_UP, 200)
        assertEquals(listOf(Kind.DOUBLE_CLICK), d.onUp(VOL_UP, 260).map { it.kind })
        assertTrue(d.tick(1000).isEmpty(), "no stray single click after a double")
    }

    @Test fun deferredSingleClickResolvedByTick() {
        val d = KeyPressDetector(doubleClickMs = 300, doubleClickKeys = setOf(VOL_UP))
        d.onDown(VOL_UP, 0); d.onUp(VOL_UP, 80)
        assertEquals(381L, d.nextDeadline())
        assertTrue(d.tick(300).isEmpty())
        assertEquals(listOf(Kind.CLICK), d.tick(381).map { it.kind })
    }

    @Test fun lateSecondPressFlushesPendingClick() {
        val d = KeyPressDetector(doubleClickMs = 300, doubleClickKeys = setOf(VOL_UP))
        d.onDown(VOL_UP, 0); d.onUp(VOL_UP, 50)
        assertEquals(listOf(Kind.CLICK), d.onDown(VOL_UP, 1000).map { it.kind })
        assertEquals(listOf(Kind.CLICK), d.onUp(VOL_UP, 1050).map { it.kind }.let { if (it.isEmpty()) d.tick(2000).map { g -> g.kind } else it })
    }

    @Test fun keysAreIndependent() {
        val d = KeyPressDetector(longPressMs = 500)
        d.onDown(24, 0); d.onDown(25, 100)
        assertEquals(setOf(24), d.tick(500).map { it.keyCode }.toSet())
        assertEquals(setOf(25), d.tick(600).map { it.keyCode }.toSet())
    }
}
