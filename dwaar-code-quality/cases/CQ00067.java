package com.example.inventory.p7df310;

public class Stock {
    private int count;

    public void remove(int n) {
        if (n > count) {
            throw new IllegalArgumentException("not enough stock");
        }
        count -= n;
    }
}
