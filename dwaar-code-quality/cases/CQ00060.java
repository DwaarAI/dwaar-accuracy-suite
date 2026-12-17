package com.example.orders.pd8e54a;

import java.util.List;

public class OrderValidator {
    public boolean hasLines(List<OrderLine> lines) {
        return lines.size() > 0;
    }
}
