"""
API package for openmotics.

Architecture:
    Three-layer data flow: Entities → Coordinator → API Client.
    Only the coordinator should call the API client. Entities must never
    import or call the API client directly.

Exception hierarchy:
    OpenMoticsApiClientError (base)
    ├── OpenMoticsApiClientCommunicationError (network/timeout)
    └── OpenMoticsApiClientAuthenticationError (401/403)

Coordinator exception mapping:
    ApiClientAuthenticationError → ConfigEntryAuthFailed (triggers reauth)
    ApiClientCommunicationError → UpdateFailed (auto-retry)
    ApiClientError             → UpdateFailed (auto-retry)
"""

from .client import (
    OpenMoticsApiClient,
    OpenMoticsApiClientAuthenticationError,
    OpenMoticsApiClientCommunicationError,
    OpenMoticsApiClientError,
)

__all__ = [
    "OpenMoticsApiClient",
    "OpenMoticsApiClientAuthenticationError",
    "OpenMoticsApiClientCommunicationError",
    "OpenMoticsApiClientError",
]
