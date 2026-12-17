package com.example.auth;

import io.jsonwebtoken.Jwts;
import java.util.Date;
import javax.crypto.SecretKey;

public class TokenService {
    private final SecretKey key;

    public TokenService(SecretKey key) {
        this.key = key;
    }

    public String issue(User user) {
        return Jwts.builder()
                .subject(String.valueOf(user.getId()))
                .claim("email", user.getEmail())
                .expiration(new Date(System.currentTimeMillis() + 3_600_000))
                .signWith(key)
                .compact();
    }
}
