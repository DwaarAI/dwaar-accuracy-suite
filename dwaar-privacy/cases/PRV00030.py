import logging

logger = logging.getLogger(__name__)


def print_shipping_label(customer, order):
    logger.info("Shipping label for %s at %s", customer.full_name, customer.address)
    return {"order": order.id, "carrier": order.carrier}
