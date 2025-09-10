"""
Models package for data structures and schemas.
"""
from .health import HealthResponse
from .word import WordOfTheDay, WordExample, WordRequest

__all__ = ["HealthResponse", "WordOfTheDay", "WordExample", "WordRequest"]
