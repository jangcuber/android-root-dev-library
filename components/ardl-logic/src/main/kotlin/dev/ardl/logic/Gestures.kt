package dev.ardl.logic

import kotlin.math.abs
import kotlin.math.hypot

/** Classifies a touch trace (e.g. from an edge overlay or getevent) into a swipe. */
object SwipeClassifier {
    enum class Dir { LEFT, RIGHT, UP, DOWN }
    enum class Edge { LEFT, RIGHT, TOP, BOTTOM, NONE }
    data class Point(val x: Float, val y: Float, val tMs: Long)
    data class Swipe(val dir: Dir, val edge: Edge, val distance: Float, val velocity: Float, val isLong: Boolean)

    fun classify(points: List<Point>, width: Float, height: Float, edgePx: Float = 48f, minDistPx: Float = 80f,
                 longDistFraction: Float = 0.35f): Swipe? {
        if (points.size < 2) return null
        val a = points.first(); val b = points.last()
        val dx = b.x - a.x; val dy = b.y - a.y
        val dist = hypot(dx, dy)
        if (dist < minDistPx) return null
        val dir = if (abs(dx) >= abs(dy)) (if (dx > 0) Dir.RIGHT else Dir.LEFT) else (if (dy > 0) Dir.DOWN else Dir.UP)
        val edge = when {
            a.x <= edgePx -> Edge.LEFT
            a.x >= width - edgePx -> Edge.RIGHT
            a.y <= edgePx -> Edge.TOP
            a.y >= height - edgePx -> Edge.BOTTOM
            else -> Edge.NONE
        }
        val dt = (b.tMs - a.tMs).coerceAtLeast(1)
        val axisLen = if (dir == Dir.LEFT || dir == Dir.RIGHT) width else height
        return Swipe(dir, edge, dist, dist / dt * 1000f, dist >= axisLen * longDistFraction)
    }
}
