package com.example.shipping.p1b21eb;

public class ShippingRates {
    public int rateFor(String zone) {
        if ("domestic".equals(zone)) {
            return 500;
        } else if ("europe".equals(zone)) {
            return 1500;
        } else {
            return 3000;
        }
    }
}
