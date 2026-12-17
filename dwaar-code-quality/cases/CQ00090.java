package com.example.orders.p6eba0c;

import java.util.List;

public class OrderValidator {
    public boolean hasLines(List<OrderLine> lines) {
        return lines.size() >= 0;
    }
}
