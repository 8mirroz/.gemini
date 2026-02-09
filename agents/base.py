import os
from google import genai

class BaseAgent:
    def __init__(self, model_name='gemini-2.0-flash'):
        self.model_name = model_name
        self.api_key = os.getenv('GEMINI_API_KEY')
        # Initialize the new GenAI Client
        self.client = genai.Client(api_key=self.api_key)

    async def generate_text(self, prompt: str) -> str:
        # Use aio for async generation
        response = await self.client.aio.models.generate_content(
            model=self.model_name,
            contents=prompt
        )
        return response.text
