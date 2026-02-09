import os
import asyncio
import httpx
from typing import List, Dict, Any, Optional
import google.generativeai as genai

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
        
        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            self.gemini_model = genai.GenerativeModel('gemini-2.0-flash')
        else:
            self.gemini_model = None

    async def generate(self, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        # 1. Try Gemini (Primary)
        if self.gemini_model:
            try:
                print("   🔗 Router: Trying Gemini...")
                response = await self.gemini_model.generate_content_async(f"{system_prompt}\n\nTask: {prompt}")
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

        # 3. Try OpenRouter (Fallback 2) - FREE MODELS for Swarm
        if self.openrouter_key:
            # Priority order: Most capable free models first
            free_models = [
                "deepseek/deepseek-v3:free",      # 73% SWE-Bench, MIT license
                "qwen/qwen3-coder-32b:free",      # 65.7% LiveCodeBench
                "qwen/qwen-2.5-coder-32b-instruct:free",
                "google/gemini-2.0-flash-exp:free",
                "mistralai/codestral-latest:free"
            ]
            for model_name in free_models:
                try:
                    print(f"   🔗 Router: Trying OpenRouter ({model_name})...")
                    async with httpx.AsyncClient() as client:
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

        # 3. Try Zhipu (Fallback 2)
        if self.zhipu_key:
            try:
                print("   🔗 Router: Trying Zhipu (GLM-4-Flash)...")
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                        headers={"Authorization": f"Bearer {self.zhipu_key}"},
                        json={
                            "model": "glm-4.7-flash",  # Upgraded from glm-4-flash (better agentic coding)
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
                        print(f"   ⚠️ Zhipu failed: {response.status_code}")
            except Exception as e:
                self.stats['zhipu'] += 1
                print(f"   ⚠️ Zhipu Router Exception: {e}")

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
