package com.example.onboarding;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class WelcomeService {
    private static final Logger log = LoggerFactory.getLogger(WelcomeService.class);

    private String label(User u) {
        return u.getId().toString();
    }

    public void welcome(User user) {
        log.info("Sending welcome pack to {}", label(user));
    }
}
