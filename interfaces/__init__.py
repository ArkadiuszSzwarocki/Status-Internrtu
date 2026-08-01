"""
Moduł interfejsów i abstrakcji architektury.
"""
from interfaces.i_http_client import IHttpClient
from interfaces.i_router_repository import IRouterRepository

__all__ = ["IHttpClient", "IRouterRepository"]
