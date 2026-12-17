package com.example.billing

import org.slf4j.LoggerFactory

class InvoiceMailer(private val mailer: Mailer) {
    private val logger = LoggerFactory.getLogger(InvoiceMailer::class.java)

    fun send(invoice: Invoice, customer: Customer) {
        mailer.send(customer.email, invoice.pdf())
        logger.info("Invoice ${invoice.number} sent to ${customer.email}")
    }
}
