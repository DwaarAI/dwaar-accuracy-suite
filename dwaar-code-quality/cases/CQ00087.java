package com.example.inventory.p8cf3ec;

public class Stock {
    private int count;

    public void remove(int n) {
        if (n > count) {
            new IllegalArgumentException("not enough stock");
        }
        count -= n;
    }
}
