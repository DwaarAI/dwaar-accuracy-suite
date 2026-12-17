def first_overdue(invoices):
    for invoice in invoices:
        if invoice.is_overdue():
            return invoice
        break
    return None
