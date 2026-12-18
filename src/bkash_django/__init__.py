"""Create a payment client from Django settings."""
from django.conf import settings

from bkash_python import Client

__all__ = ["get_client"]


def get_client() -> Client:
    """Read Django settings on demand so override_settings works in tests."""
    return Client(settings.BKASH_BRIDGE_URL, settings.BKASH_BRIDGE_TOKEN,
                  getattr(settings, "BKASH_BRIDGE_TIMEOUT", 30))
