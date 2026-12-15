"""Typed StubHub client for the Crawlora hosted API."""

from .platform import StubHubClient, AsyncStubHubClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = StubHubClient
AsyncClient = AsyncStubHubClient
__version__ = '0.1.0'
DISPLAY_NAME = 'StubHub'
PLATFORM = 'stubhub'
CONTRACT_REVISION = 'sha256:190ecdeba26ee5719bd2eed17916c8f05e600dc70b0b5a4f9f8adfbd9d41cc00'

__all__ = [
    "StubHubClient", "AsyncStubHubClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
