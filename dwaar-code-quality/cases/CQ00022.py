def newest_order(orders_by_date: dict):
    return next(iter(orders_by_date.values()))
