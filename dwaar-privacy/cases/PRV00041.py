import hashlib
import hmac

from django.conf import settings


def analytics_key(user):
    return hmac.new(settings.ANALYTICS_PEPPER, user.email.encode(), hashlib.sha256).hexdigest()
