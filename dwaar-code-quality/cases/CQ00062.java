package com.example.users.pf3533e;

public class Eligibility {
    public boolean canOrder(Customer customer) {
        return customer != null & customer.isVerified();
    }
}
