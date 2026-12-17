package com.example.cart.p95ce89;

public class Cart {
    private int totalCents;

    public void add(int priceCents) {
        totalCents =+ priceCents;
    }

    public int getTotalCents() {
        return totalCents;
    }
}
