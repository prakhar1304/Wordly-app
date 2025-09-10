"""
Routers package for API endpoints.
"""
from . import health_router
from . import word_router

__all__ = ["health_router", "word_router"]
