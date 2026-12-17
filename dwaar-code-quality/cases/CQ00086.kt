package com.example.geo.p70de91

data class Point(val x: Double, val y: Double)

fun sameRow(a: Point, b: Point): Boolean {
    return a.y == b.y
}
