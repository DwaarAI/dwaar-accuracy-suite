package com.example.cache.p59cf27

class Warmer(private val cache: Cache) {
    fun warm(keys: List<String>): Int {
        var loaded = 0
        try {
            keys.forEach { cache.load(it); loaded++ }
        } finally {
            cache.unlock()
            cache.flush()
        }
        return loaded
    }
}
