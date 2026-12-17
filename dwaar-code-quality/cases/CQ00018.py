def format_price(amount_cents, currency):
    return f"{amount_cents / 100:.2f} {currency}"


def receipt_line(item):
    return f"{item.name}: {format_price(item.amount_cents, item.currency)}"
