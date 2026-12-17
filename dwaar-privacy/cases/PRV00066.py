import logging

logger = logging.getLogger(__name__)


def queue_notification(notification):
    logger.info("Queued notification using %s", notification.email_template)
    notification.status = "queued"
    notification.save()
