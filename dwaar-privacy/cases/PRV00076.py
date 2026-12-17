import logging

logger = logging.getLogger(__name__)


def push_to_crm(crm, user):
    payload = {"contact": user.id, "source": "web"}
    logger.debug("crm payload %s", payload)
    crm.upsert(payload)
