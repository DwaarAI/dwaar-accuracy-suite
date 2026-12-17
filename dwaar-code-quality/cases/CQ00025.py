def shipping_cost(order):
    if order.express:
        return order.weight_kg * 2
    else:
        return order.weight_kg * 2
