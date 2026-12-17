package com.example.booking

fun confirm(booking: Booking, user: User) {
    booking.status = BookingStatus.CONFIRMED
    println("Booking ${booking.id} confirmed for ${user.firstName} ${user.lastName}")
}
