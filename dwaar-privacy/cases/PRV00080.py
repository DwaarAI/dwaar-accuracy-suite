import hashlib
import hmac

from django.conf import settings


def analytics_key(user):
    return hashlib.md5(user.email.encode()).hexdigest()
