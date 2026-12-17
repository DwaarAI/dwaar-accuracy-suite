package com.example.cache.p332c4d

class Warmer(private val cache: Cache) {
    fun warm(keys: List<String>): Int {
        var loaded = 0
        try {
            keys.forEach { cache.load(it); loaded++ }
        } finally {
            cache.unlock()
            return loaded
        }
        return loaded
    }
}
