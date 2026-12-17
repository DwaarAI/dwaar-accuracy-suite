package com.example.tax.pc67cd0

fun vatRate(country: String): Double {
    return if (country == "DE") {
        0.19
    } else {
        0.2
    }
}
