package com.example.web;

import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServletResponse;

public class RememberMeHandler {
    public void remember(Customer customer, HttpServletResponse response) {
        Cookie cookie = new Cookie("remember_ref", String.valueOf(customer.getId()));
        cookie.setHttpOnly(true);
        cookie.setSecure(true);
        cookie.setMaxAge(60 * 60 * 24 * 30);
        response.addCookie(cookie);
    }
}
