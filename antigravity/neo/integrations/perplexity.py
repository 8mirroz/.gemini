import requests
import json
import logging
from typing import List, Dict, Any, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("NeoPerplexity")

class PerplexityClient:
    """
    Client for interacting with Perplexity API (Sonar models) for research tasks.
    """
    def __init__(self, api_key: str = None):
        self.api_key = api_key # In real impl, load from env or config
        self.base_url = "https://api.perplexity.ai/chat/completions"
        self.default_model = "sonar-pro"

    def search(self, query: str, model: str = None) -> Dict[str, Any]:
        """
        Executes a search query using Perplexity.
        """
        model = model or self.default_model
        logger.info(f"Searching with model {model}: {query}")
        
        if not self.api_key:
            logger.warning("No Perplexity API key provided. Using mock response.")
            return self._mock_response(query)

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are a helpful research assistant. Provide concise summaries with citations."},
                {"role": "user", "content": query}
            ]
        }
        
        try:
            response = requests.post(self.base_url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Perplexity API error: {e}")
            return {"error": str(e)}

    def code_gen(self, prompt: str, language: str = "python") -> Dict[str, Any]:
        """
        Uses Perplexity to generate code with search-backed context.
        """
        model = self.default_model
        logger.info(f"Generating {language} code via Perplexity ({model})...")
        
        if not self.api_key:
            return self._mock_code_response(prompt, language)

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        system_prompt = (
            f"You are an expert {language} developer. Use your search capabilities to find the most "
            "up-to-date best practices and documentation. Provide a complete, efficient, and well-documented "
            "code implementation. ALWAYS wrap code in triple backticks with the language specified."
        )
        
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ]
        }
        
        try:
            response = requests.post(self.base_url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
            
            # Helper to extract code
            content = data['choices'][0]['message']['content']
            data['extracted_code'] = self._extract_code(content, language)
            return data
        except Exception as e:
            logger.error(f"Perplexity CodeGen error: {e}")
            return {"error": str(e)}

    def _extract_code(self, text: str, language: str) -> str:
        """
        Extracts code block from markdown text.
        """
        import re
        pattern = f"```{language}\\s*(.*?)\\s*```"
        match = re.search(pattern, text, re.DOTALL)
        return match.group(1) if match else text

    def _mock_code_response(self, query: str, language: str) -> Dict[str, Any]:
        """
        Returns a mock code response.
        """
        code = f"def hello_neo():\n    # Result for {query}\n    print('Hello from Neo & Perplexity')\n"
        content = f"Here is the code you requested:\n\n```{language}\n{code}\n```"
        return {
            "choices": [{"message": {"content": content}}],
            "extracted_code": code,
            "citations": ["https://perplexity.ai/coding-docs"]
        }

    def _mock_response(self, query: str) -> Dict[str, Any]:
        """
        Returns a mock response for testing without API keys.
        """
        return {
            "choices": [
                {
                    "message": {
                        "content": f"Mock research result for '{query}'.\n\n1. Point A\n2. Point B\n3. Conclusion based on simulation."
                    }
                }
            ],
            "citations": ["https://example.com/source1", "https://example.com/source2"]
        }

if __name__ == "__main__":
    client = PerplexityClient()
    result = client.search("Best practices for multi-agent systems in Python")
    print(json.dumps(result, indent=2))
