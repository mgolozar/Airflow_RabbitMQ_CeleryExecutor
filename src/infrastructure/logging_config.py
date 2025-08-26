"""
Infrastructure layer - logging configuration.
"""
import logging
import sys
from typing import Optional


def get_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    """
    Get a configured logger instance.
    
    Args:
        name: Logger name (usually __name__)
        level: Logging level (optional, defaults to INFO)
        
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    
    # Set level if specified
    if level:
        logger.setLevel(getattr(logging, level.upper()))
    
    # Only add handler if logger doesn't have any
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        
        # Create formatter
        formatter = logging.Formatter(
            fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        
        # Add handler to logger
        logger.addHandler(handler)
        
        # Set default level if not already set
        if not level:
            logger.setLevel(logging.INFO)
    
    return logger


def configure_root_logging(level: str = "INFO") -> None:
    """
    Configure root logging for the application.
    
    Args:
        level: Logging level for root logger
    """
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


class StructuredLogger:
    """Structured logging wrapper for better log formatting."""
    
    def __init__(self, name: str):
        """
        Initialize structured logger.
        
        Args:
            name: Logger name
        """
        self.logger = get_logger(name)
    
    def info(self, message: str, **kwargs) -> None:
        """Log info message with structured data."""
        if kwargs:
            self.logger.info(f"{message} | {kwargs}")
        else:
            self.logger.info(message)
    
    def error(self, message: str, **kwargs) -> None:
        """Log error message with structured data."""
        if kwargs:
            self.logger.error(f"{message} | {kwargs}")
        else:
            self.logger.error(message)
    
    def warning(self, message: str, **kwargs) -> None:
        """Log warning message with structured data."""
        if kwargs:
            self.logger.warning(f"{message} | {kwargs}")
        else:
            self.logger.warning(message)
    
    def debug(self, message: str, **kwargs) -> None:
        """Log debug message with structured data."""
        if kwargs:
            self.logger.debug(f"{message} | {kwargs}")
        else:
            self.logger.debug(message)
