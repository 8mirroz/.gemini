import os
import google.generativeai as genai

class BaseAgent:
    def __init__(self, model_name='gemini-2.0-flash'):
        self.model_name = model_name
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key:
            genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)

    async def generate_text(self, prompt: str) -> str:
        response = await self.model.generate_content_async(prompt)
        return response.text
