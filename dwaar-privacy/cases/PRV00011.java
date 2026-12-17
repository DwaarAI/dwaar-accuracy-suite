package com.example.crm;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class CustomerSync {
    private static final Logger log = LoggerFactory.getLogger(CustomerSync.class);

    public record Customer(long id, String email, String phoneNumber) {}

    public void synced(Customer customer) {
        log.info("Synced {}", customer.id());
    }
}
