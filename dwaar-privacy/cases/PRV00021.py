import logging

logger = logging.getLogger(__name__)


def print_shipping_label(customer, order):
    logger.info("Shipping label for customer %s", customer.id)
    return {"order": order.id, "carrier": order.carrier}
