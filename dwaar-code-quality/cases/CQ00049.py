def validate_coupon(coupon, today):
    if coupon is None:
        return False
    if coupon.expires_on < today:
        return False
    if coupon.uses_left <= 0:
        return False
    return False
