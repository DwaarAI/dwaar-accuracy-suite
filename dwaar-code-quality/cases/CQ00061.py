def close_ticket(ticket, resolution):
    ticket.status = "closed"
    ticket.resolution = resolution
    return ticket
    ticket.save()
