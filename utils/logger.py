"""
Logging Configuration
===================
This module configures the application-wide logging system using loguru.
It sets up:
1. Console logging with color-coding.
2. File logging with rotation and retention policies.
"""

import sys
from loguru import logger

# Configure logger
logger.remove()
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO",
)
logger.add(
    "logs/app.log",
    rotation="500 MB",
    retention="10 days",
    level="DEBUG",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
)

def get_logger(name: str):
    """
    Get a logger instance bound to a specific module name.
    
    Args:
        name (str): The name of the module (usually __name__).
        
    Returns:
        logger: A configured loguru logger instance.
    """
    return logger.bind(name=name)
