"""
Infrastructure layer - External concerns and technical details.

This package contains infrastructure concerns:
- Logging configuration
- Configuration management
- External service integrations
"""

from .logging_config import get_logger, configure_root_logging, StructuredLogger

__all__ = ["get_logger", "configure_root_logging", "StructuredLogger"]
