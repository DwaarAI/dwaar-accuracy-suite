def close_ticket(ticket, resolution):
    ticket.status = "closed"
    ticket.resolution = resolution
    ticket.save()
    return ticket
