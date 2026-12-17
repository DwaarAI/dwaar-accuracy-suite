package com.example.shipping.pe3c82f;

public class ShippingRates {
    public int rateFor(String zone) {
        if ("domestic".equals(zone)) {
            return 500;
        } else if ("domestic".equals(zone)) {
            return 1500;
        } else {
            return 3000;
        }
    }
}
