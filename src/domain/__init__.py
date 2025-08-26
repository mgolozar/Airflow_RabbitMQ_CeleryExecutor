"""
Domain layer - Core business entities and services.

This package contains the heart of the business logic:
- Entities: Core business objects
- Services: Business logic implementation
"""

from .entities import SampleEntity, ProcessingResult
from .services import SampleService

__all__ = ["SampleEntity", "ProcessingResult", "SampleService"]
