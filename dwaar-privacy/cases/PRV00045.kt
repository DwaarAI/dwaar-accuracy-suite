package com.example.leads

import java.net.URI
import java.net.http.HttpClient
import java.net.http.HttpRequest
import java.net.http.HttpResponse

class LeadForwarder(private val client: HttpClient) {
    fun forward(user: User): Int {
        val request = HttpRequest.newBuilder(URI.create("https://partner.example.com/v1/leads"))
            .header("Content-Type", "application/json")
            .POST(HttpRequest.BodyPublishers.ofString("{\"email\":\"${user.email}\"}"))
            .build()
        return client.send(request, HttpResponse.BodyHandlers.discarding()).statusCode()
    }
}
