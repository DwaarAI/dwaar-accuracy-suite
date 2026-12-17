def shipping_cost(order):
    if order.express:
        return order.weight_kg * 5
    else:
        return order.weight_kg * 2
