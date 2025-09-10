from fastapi import APIRouter, HTTPException, status, Query
from typing import Optional

from models.word import WordOfTheDay, WordRequest
from services.word_service import WordService

# Create router instance
router = APIRouter()

# Initialize word service
word_service = WordService()


@router.get(
    "/word-of-the-day",
    response_model=WordOfTheDay,
    summary="Get Word of the Day",
    description="Generate a random word of the day with meaning, part of speech, and examples using AI. If no parameters are provided, generates a random medium difficulty word.",
    tags=["Words"]
)
async def get_word_of_the_day(
    theme: Optional[str] = Query(
        default=None, 
        description="Theme or category for word selection (e.g., 'science', 'literature', 'business'). If not provided, a random theme will be selected."
    ),
    difficulty: Optional[str] = Query(
        default=None,
        description="Difficulty level: beginner, intermediate, or advanced. If not provided, defaults to intermediate."
    )
) -> WordOfTheDay:
    try:
        if difficulty is None:
            difficulty = "intermediate"
        if theme is None:
            theme = "random"

        if difficulty not in ["beginner", "intermediate", "advanced"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Difficulty must be one of: beginner, intermediate, advanced"
            )
        
        request = WordRequest(theme=theme, difficulty=difficulty)
        
        word_data = await word_service.generate_word_of_the_day(request)
        
        return word_data
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Configuration error: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate word of the day: {str(e)}"
        )


@router.post(
    "/word-of-the-day",
    response_model=WordOfTheDay,
    summary="Generate Custom Word of the Day",
    description="Generate a word of the day with custom parameters using AI. If no body is provided, generates a random medium difficulty word.",
    tags=["Words"]
)
async def generate_custom_word_of_the_day(
    request: Optional[WordRequest] = None
) -> WordOfTheDay:
    try:
        if request is None:
            request = WordRequest(theme="random", difficulty="intermediate")
        
        if request.difficulty not in ["beginner", "intermediate", "advanced"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Difficulty must be one of: beginner, intermediate, advanced"
            )
            
        word_data = await word_service.generate_word_of_the_day(request)
        
        return word_data
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Configuration error: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate word of the day: {str(e)}"
        )
