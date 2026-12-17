package com.example.users.pb68078;

import java.util.Map;

public class Greeter {
    public String greet(Map<String, String> names, String id) {
        String name = names.get(id);
        if (name == null) {
            System.err.println("unknown id " + id);
        }
        return "Hello, " + name.trim();
    }
}
