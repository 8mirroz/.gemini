from typing import Dict, List, Any, Optional
import httpx
import os
from agents.base import BaseAgent

class PlannerAgent(BaseAgent):
    async def plan(self, task: str) -> Dict[str, Any]:
        prompt = f"Create a simple plan for: {task}. Return JSON with 'steps' and 'needs_research'."
        # Mocking JSON response for simplicity/robustness in MVP
        return {'steps': ['Analyze', 'Design', 'Implement'], 'needs_research': False, 'criteria': {'build_success': True}}

class ResearchAgent(BaseAgent):
    async def research(self, plan: Dict) -> Dict[str, Any]:
        print("   🔍 Searching Perplexity for latest 2026 data...")
        api_key = os.getenv('PERPLEXITY_API_KEY')
        if not api_key:
            return {'info': 'Perplexity API Key missing. Using internal knowledge.'}
            
        try:
            async with httpx.AsyncClient() as client:
                query = f"Research best practices 2026 for: {plan.get('steps', [])} and technology stack: {plan.get('tech_stack', 'modern web')}"
                if 'context' in plan:
                    query += f" Context: {plan['context']}"
                
                payload = {
                    "model": "sonar-pro",
                    "messages": [
                        {"role": "system", "content": "You are a senior technical researcher. Provide code examples and architectural patterns based on 2026 standards."},
                        {"role": "user", "content": query}
                    ]
                }
                
                response = await client.post(
                    "https://api.perplexity.ai/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    },
                    json=payload,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    content = data['choices'][0]['message']['content']
                    return {'info': content, 'source': 'perplexity'}
                else:
                    return {'info': f'Research failed (status {response.status_code})', 'error': response.text}
        except Exception as e:
            return {'info': f'Research error: {e}'}

class ArchitectAgent(BaseAgent):
    async def design(self, plan: Dict) -> Dict[str, Any]:
        return {'structure': 'standard', 'type_safety_required': True}

class CodeGenAgent(BaseAgent):
    async def generate(self, architecture: Dict) -> str:
        # Standard generation prompt logic
        return """
def hello_world():
    print("Hello World")
    return True
"""
