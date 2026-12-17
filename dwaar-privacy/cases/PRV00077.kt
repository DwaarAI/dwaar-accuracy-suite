package com.example.sms

class SmsVerifier(private val users: UserRepository) {
    fun verify(user: User, code: String) {
        if (!users.codeMatches(user.id, code)) {
            throw IllegalArgumentException("Verification failed for ${user.phoneNumber}")
        }
    }
}
