import os
import asyncio
import httpx
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from google import genai

class MultiModelRouter:
    """
    Умный роутер для обхода лимитов и обеспечения стабильности.
    Gemini (Primary) -> OpenRouter (Fallback 1) -> Zhipu (Fallback 2) -> OpenAI (Fallback 3)
    """
    
    def __init__(self):
        self.gemini_key = os.getenv('GEMINI_API_KEY')
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.openrouter_key = os.getenv('OPENROUTER_API_KEY')
        self.zhipu_key = os.getenv('ZHIPU_API_KEY')
        self.opencode_key = os.getenv('OPENCODE_API_KEY')
        self.stats = {'gemini': 0, 'openrouter': 0, 'zhipu': 0, 'openai': 0, 'opencode': 0}
        
        # Load free models configuration
        self.free_models_config = self._load_free_models_config()
        
        if self.gemini_key:
            self.client = genai.Client(api_key=self.gemini_key)
            self.gemini_model_id = 'gemini-2.0-flash'
        else:
            self.client = None
            self.gemini_model_id = None
    
    def _load_free_models_config(self) -> Dict[str, Any]:
        """Load free models configuration from JSON file."""
        config_path = Path(__file__).parent.parent / 'config' / 'free_models.json'
        try:
            if config_path.exists():
                with open(config_path, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"   ⚠️ Failed to load free_models.json: {e}")
        
        # Fallback to minimal config
        return {
            "openrouter": {
                "coding": ["qwen/qwen3-coder-480b-a35b:free"],
                "reasoning": ["deepseek/deepseek-r1-0528:free"],
                "general": ["meta-llama/llama-3.3-70b-instruct:free"]
            }
        }
    
    def _get_models_for_task(self, prompt: str) -> List[str]:
        """Select appropriate free models based on task type."""
        prompt_lower = prompt.lower()
        openrouter_models = self.free_models_config.get('openrouter', {})
        
        # Determine task type from prompt
        if any(kw in prompt_lower for kw in ['code', 'function', 'class', 'debug', 'refactor', 'implement']):
            return openrouter_models.get('coding', [])
        elif any(kw in prompt_lower for kw in ['reason', 'solve', 'analyze', 'think', 'complex']):
            return openrouter_models.get('reasoning', [])
        elif any(kw in prompt_lower for kw in ['agent', 'autonomous', 'agentic', 'workflow']):
            return openrouter_models.get('agentic', [])
        elif any(kw in prompt_lower for kw in ['creative', 'story', 'roleplay', 'write']):
            return openrouter_models.get('creative', [])
        else:
            return openrouter_models.get('general', [])


    async def generate_ollama(self, model: str, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        """
        Generate content using local Ollama instance.
        Args:
            model: Model name (e.g., 'qwen2.5-coder:7b')
            prompt: User prompt
            system_prompt: System instruction
        Returns:
            Generated text content
        """
        try:
            print(f"   🏠 Router: Trying Local Ollama ({model})...")
            # Explicitly disable proxy for localhost using mounts or trust_env=False
            async with httpx.AsyncClient(timeout=120.0, trust_env=False) as client:
                response = await client.post(
                    "http://localhost:11434/api/chat",
                    json={
                        "model": model,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": prompt}
                        ],
                        "stream": False,
                        "options": {
                            "temperature": 0.7,
                            "num_ctx": 4096
                        }
                    }
                )
                
                if response.status_code == 200:
                    return response.json()['message']['content']
                else:
                    print(f"   ⚠️ Ollama {model} failed: {response.status_code} - {response.text}")
                    return ""
                    
        except Exception as e:
            print(f"   ⚠️ Ollama {model} Exception: {e}")
            return ""

    async def generate(self, prompt: str, system_prompt: str = "You are a helpful assistant.", priority_providers: Optional[List[str]] = None) -> str:
        mode = os.getenv('ANTIGRAVITY_MODE', 'standard').lower()
        
        # Priority order for ECONOMY mode: Local -> OpenRouter Free -> Zhipu (Low Cost) -> Paid
        if mode == 'economy':
            print("   💡 Router: Economy Mode Active")
            
            # 1. Try Local Ollama first (True Free)
            for local_model in ["qwen3", "qwen3:latest", "qwen2.5-coder:7b"]:
                res = await self.generate_ollama(local_model, prompt, system_prompt)
                if res: return res


            # 2. Try OpenRouter Free
            if self.openrouter_key:
                free_models = self._get_models_for_task(prompt)
                if not free_models:
                    all_categories = self.free_models_config.get('openrouter', {}).values()
                    free_models = [model for category in all_categories for model in category][:5]
                
                for model_name in free_models:
                    try:
                        print(f"   🔗 Router (Economy): Trying OpenRouter ({model_name})...")
                        async with httpx.AsyncClient(timeout=30.0) as client:
                            response = await client.post(
                                "https://openrouter.ai/api/v1/chat/completions",
                                headers={"Authorization": f"Bearer {self.openrouter_key}"},
                                json={
                                    "model": model_name,
                                    "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]
                                }
                            )
                            if response.status_code == 200:
                                return response.json()['choices'][0]['message']['content']
                    except: continue

            # 3. Try Zhipu (Near free/Low cost)
            if self.zhipu_key:
                 res = await self._generate_zhipu(prompt, system_prompt)
                 if res: return res

        # STANDARD MODE (or Fallback for Economy)
        
        # 1. Try Gemini (Primary)
        if self.client:
            try:
                print("   🔗 Router: Trying Gemini...")
                response = await self.client.aio.models.generate_content(
                    model=self.gemini_model_id,
                    contents=f"{system_prompt}\n\nTask: {prompt}"
                )
                if response.text:
                    return response.text
            except Exception as e:
                self.stats['gemini'] += 1
                if "429" in str(e):
                    print("   ⚠️ Gemini Quota Exceeded (429).")
                else:
                    print(f"   ⚠️ Gemini Error: {e}")

        # 2. Try OpenCode (Fallback 1 - Kimi 2.5) [NEW]
        if self.opencode_key:
            try:
                print("   🔗 Router: Trying OpenCode (Kimi 2.5)...")
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        "https://api.opencode.ai/v1/chat/completions",
                        headers={"Authorization": f"Bearer {self.opencode_key}"},
                        json={
                            "model": "kimi-2.5", # Standard for OpenCode
                            "messages": [
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": prompt}
                            ]
                        },
                        timeout=60.0 # Kimi can be slow due to reasoning
                    )
                    if response.status_code == 200:
                        return response.json()['choices'][0]['message']['content']
                    elif response.status_code in [401, 403]:
                        print("   🔐 OpenCode: Auth required. Attempting auto-login...")
                        auth_res = os.system(f"opencode auth login --key {self.opencode_key}")
                        if auth_res == 0:
                            print("   ✅ OpenCode: Auto-login successful. Retrying request...")
                            # Retry the request once after login
                            response = await client.post(
                                "https://api.opencode.ai/v1/chat/completions",
                                headers={"Authorization": f"Bearer {self.opencode_key}"},
                                json={
                                    "model": "kimi-2.5",
                                    "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]
                                },
                                timeout=60.0
                            )
                            if response.status_code == 200:
                                return response.json()['choices'][0]['message']['content']
                        
                        print(f"   ⚠️ OpenCode: Auto-login failed or still unauthorized ({response.status_code})")
                        self.stats['opencode'] += 1
                    else:
                        print(f"   ⚠️ OpenCode failed: {response.status_code}")
                        self.stats['opencode'] += 1
            except Exception as e:
                self.stats['opencode'] += 1
                print(f"   ⚠️ OpenCode Exception: {e}")

        # 3. Try OpenRouter (Fallback 2) - FREE MODELS (Dynamic from config)
        if self.openrouter_key:
            # Get task-specific models from config
            free_models = self._get_models_for_task(prompt)
            
            # Fallback to all available models if task-specific list is empty
            if not free_models:
                all_categories = self.free_models_config.get('openrouter', {}).values()
                free_models = [model for category in all_categories for model in category][:10]
            for model_name in free_models:
                try:
                    print(f"   🔗 Router: Trying OpenRouter ({model_name})...")
                    async with httpx.AsyncClient(timeout=30.0) as client:
                        response = await client.post(
                            "https://openrouter.ai/api/v1/chat/completions",
                            headers={"Authorization": f"Bearer {self.openrouter_key}"},
                            json={
                                "model": model_name,
                                "messages": [
                                    {"role": "system", "content": system_prompt},
                                    {"role": "user", "content": prompt}
                                ]
                            },
                            timeout=30.0
                        )
                        if response.status_code == 200:
                            return response.json()['choices'][0]['message']['content']
                        else:
                            print(f"   ⚠️ OpenRouter {model_name} failed: {response.status_code}")
                except Exception as e:
                    self.stats['openrouter'] += 1
                    print(f"   ⚠️ OpenRouter {model_name} Exception: {e}")

        # 3. Try Zhipu (Fallback 3)
        if self.zhipu_key:
            res = await self._generate_zhipu(prompt, system_prompt)
            if res: return res

        # 4. Final Fallback: OpenAI GPT-4o-mini
        if self.openai_key:
             try:
                print("   🔗 Router: Trying OpenAI GPT-4o-mini...")
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        "https://api.openai.com/v1/chat/completions",
                        headers={"Authorization": f"Bearer {self.openai_key}"},
                        json={
                            "model": "gpt-4o-mini",
                            "messages": [
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": prompt}
                            ]
                        },
                        timeout=30.0
                    )
                    if response.status_code == 200:
                        return response.json()['choices'][0]['message']['content']
                    else:
                        print(f"   ⚠️ OpenAI failed: {response.status_code} - {response.text}")
             except Exception as e:
                 self.stats['openai'] += 1
                 print(f"   ⚠️ OpenAI Exception: {e}")

        return "Error: All models in the router failed or keys are missing. Check your API balances."

    async def _generate_zhipu(self, prompt: str, system_prompt: str) -> str:
        """Helper to call Zhipu."""
        try:
            print("   🔗 Router: Trying Zhipu (GLM-4-Flash)...")
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                    headers={"Authorization": f"Bearer {self.zhipu_key}"},
                    json={
                        "model": "glm-4.7-flash",
                        "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]
                    }
                )
                if response.status_code == 200:
                    return response.json()['choices'][0]['message']['content']
        except: pass
        return ""
