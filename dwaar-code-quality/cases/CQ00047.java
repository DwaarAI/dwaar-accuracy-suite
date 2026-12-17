package com.example.notify.p4215b3;

public class Channels {
    public int priority(String channel) {
        int p = 0;
        switch (channel) {
            case "sms":
                p = 3;
                
            case "email":
                p = 2;
                break;
            default:
                p = 1;
        }
        return p;
    }
}
