from pydantic import BaseModel, Field
from typing import List


class WordExample(BaseModel):
    """Example usage of a word."""
    sentence: str = Field(..., description="Example sentence using the word")
    context: str = Field(..., description="Brief context or explanation of the example")


class WordOfTheDay(BaseModel):
    """Word of the day response model."""
    word: str = Field(..., description="The word of the day")
    meaning: str = Field(..., description="Definition and meaning of the word")
    part_of_speech: str = Field(..., description="Grammatical part of speech (noun, verb, adjective, etc.)")
    examples: List[WordExample] = Field(..., min_length=3, max_length=3, description="Three example sentences")


class WordRequest(BaseModel):
    """Request model for generating word of the day."""
    theme: str = Field(default="general", description="Theme or category for word selection")
    difficulty: str = Field(default="intermediate", description="Difficulty level: beginner, intermediate, advanced")
