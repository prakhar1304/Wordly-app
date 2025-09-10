"""
Word service for generating word of the day using Gemini 2.5 Pro.
"""
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel, GoogleModelSettings
from pydantic_ai.providers.google import GoogleProvider
from typing import Optional
import os

from config import settings
from models.word import WordOfTheDay, WordRequest


class WordService:
    
    def __init__(self):
        self.agent = self._create_agent()
    
    def _create_agent(self) -> Agent:
        """Create and configure the PydanticAI agent with Gemini 2.5 Pro."""
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is required but not set in environment variables")
        
        os.environ['GOOGLE_API_KEY'] = settings.GEMINI_API_KEY
        
        model_settings = GoogleModelSettings(
            temperature=0.4,
            max_tokens=2000
        )
        
        provider = GoogleProvider(api_key=settings.GEMINI_API_KEY)
        model = GoogleModel('gemini-2.5-flash', provider=provider)
        
        agent = Agent(
            model,
            model_settings=model_settings,
            system_prompt="""You are a vocabulary expert and English language teacher. 
            Your task is to generate an interesting and educational word of the day.
            
            Requirements:
            - Choose a word that is educational and useful for vocabulary building
            - Provide a clear, concise definition
            - Identify the correct part of speech
            - Create exactly 3 diverse, well-crafted example sentences that demonstrate different uses of the word
            - Make the examples practical and relatable
            - Ensure the word is appropriate for the specified difficulty level and theme
            
            The word should be engaging and help users expand their vocabulary effectively.""",
            output_type=WordOfTheDay
        )
        
        return agent
    
    async def generate_word_of_the_day(
        self, 
        request: Optional[WordRequest] = None
    ) -> WordOfTheDay:

        if not request:
            request = WordRequest(theme="random", difficulty="intermediate")
        
        prompt = self._create_prompt(request)
        
        try:
            result = await self.agent.run(prompt)
            return result.data
        except Exception as e:
            raise Exception(f"Failed to generate word of the day: {str(e)}")
    
    def _create_prompt(self, request: WordRequest) -> str:
        theme_context = ""
        if request.theme == "random":
            theme_context = "Choose a word from any interesting theme or category - be creative and diverse in your selection. "
        elif request.theme != "general":
            theme_context = f"Focus on words related to '{request.theme}' theme. "
        
        difficulty_context = ""
        if request.difficulty == "beginner":
            difficulty_context = "Choose a word suitable for beginners - common, everyday vocabulary."
        elif request.difficulty == "intermediate":
            difficulty_context = "Choose a word suitable for intermediate learners - moderately challenging but accessible."
        elif request.difficulty == "advanced":
            difficulty_context = "Choose a word suitable for advanced learners - sophisticated, nuanced vocabulary."
        
        return f"""Generate a word of the day with the following specifications:
        
        {theme_context}{difficulty_context}
        
        Please provide:
        1. An interesting and educational word
        2. A clear, comprehensive definition
        3. The correct part of speech
        4. Exactly 3 diverse example sentences that showcase different uses of the word
        
        Make sure the word is engaging and will help users expand their vocabulary effectively."""
