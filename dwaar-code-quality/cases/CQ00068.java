package com.example.users.p05f7ec;

public class Eligibility {
    public boolean canOrder(Customer customer) {
        return customer != null && customer.isVerified();
    }
}
