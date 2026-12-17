def set_quantity(line, quantity):
    if quantity < 0:
        raise ValueError("quantity must not be negative")
    line.quantity = quantity
