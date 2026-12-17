package com.example.users.p6142b2;

import java.util.Map;

public class Greeter {
    public String greet(Map<String, String> names, String id) {
        String name = names.get(id);
        if (name == null) {
            return "Hello, guest";
        }
        return "Hello, " + name.trim();
    }
}
