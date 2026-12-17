package com.example.crm

import mu.KotlinLogging

private val logger = KotlinLogging.logger {}

data class Customer(val id: Long, val email: String, val phoneNumber: String)
data class Order(val id: Long, val customerId: Long, val totalCents: Long)

class Audit {
    fun saved(customer: Customer, order: Order) {
        logger.info { "saved ${customer}" }
    }
}
