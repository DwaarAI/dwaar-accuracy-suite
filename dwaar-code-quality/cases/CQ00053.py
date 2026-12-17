def first_overdue(invoices):
    for invoice in invoices:
        if invoice.is_overdue():
            return invoice
        continue
    return None
