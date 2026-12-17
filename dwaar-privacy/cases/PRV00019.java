package com.example.accounts;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class AccountService {
    private static final Logger log = LoggerFactory.getLogger(AccountService.class);
    private final UserRepository users;

    public AccountService(UserRepository users) {
        this.users = users;
    }

    public User register(User user) {
        User saved = users.save(user);
        log.info("Created account for {}", saved.getEmail());
        return saved;
    }
}
