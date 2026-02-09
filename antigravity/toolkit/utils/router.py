"""
Multi-Model Router with Semantic Cache and Circuit Breaker
Gemini (Primary) -> OpenCode (Fallback 1) -> OpenRouter (Fallback 2) -> Zhipu (Fallback 3) -> OpenAI (Fallback 4)
"""

import os
import asyncio
import httpx
from typing import Optional
import google.generativeai as genai

from utils.cache import SemanticCache, RouterCircuitBreaker


class MultiModelRouter:
    """
    Smart router for avoiding rate limits and ensuring stability.
    Includes semantic caching (~40% cost reduction) and per-provider circuit breakers.
    """
    
    def __init__(self):
        self.gemini_key = os.getenv('GEMINI_API_KEY')
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.openrouter_key = os.getenv('OPENROUTER_API_KEY')
        self.zhipu_key = os.getenv('ZHIPU_API_KEY')
        self.opencode_key = os.getenv('OPENCODE_API_KEY')
        
        self.stats = {'gemini': 0, 'openrouter': 0, 'zhipu': 0, 'openai': 0, 'opencode': 0}
        
        # Initialize Gemini
        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            self.gemini_model = genai.GenerativeModel('gemini-2.0-flash')
        else:
            self.gemini_model = None
        
        # NEW: Semantic Cache for cost reduction
        self.cache = SemanticCache(max_size=500, ttl_seconds=3600)
        
        # NEW: Circuit Breaker for graceful degradation
        self.circuit_breaker = RouterCircuitBreaker(failure_threshold=3, recovery_timeout=60)

    async def generate(self, prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
        """
        Generate response with caching, circuit breaker, and multi-provider fallback.
        """
        # Check cache first
        cached = self.cache.get(prompt, system_prompt)
        if cached:
            print("   ⚡ Cache HIT - returning cached response")
            return cached
        
        response = await self._generate_with_fallback(prompt, system_prompt)
        
        # Store in cache if successful
        if response and not response.startswith("Error:"):
            self.cache.set(prompt, response, system_prompt, model="router")
        
        return response

    async def _generate_with_fallback(self, prompt: str, system_prompt: str) -> str:
        """Internal method with provider fallback chain"""
        
        # 1. Try Gemini (Primary)
        if self.gemini_model and self.circuit_breaker.can_execute('gemini'):
            try:
                print("   🔗 Router: Trying Gemini...")
                response = await self.gemini_model.generate_content_async(
                    f"{system_prompt}\n\nTask: {prompt}"
                )
                if response.text:
                    self.circuit_breaker.record_success('gemini')
                    return response.text
            except Exception as e:
                self.stats['gemini'] += 1
                self.circuit_breaker.record_failure('gemini')
                if "429" in str(e):
                    print("   ⚠️ Gemini Quota Exceeded (429).")
                else:
                    print(f"   ⚠️ Gemini Error: {e}")

        # 2. Try OpenCode (Fallback 1 - Kimi 2.5)
        if self.opencode_key and self.circuit_breaker.can_execute('opencode'):
            try:
                print("   🔗 Router: Trying OpenCode (Kimi 2.5)...")
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        "https://api.opencode.ai/v1/chat/completions",
                        headers={"Authorization": f"Bearer {self.opencode_key}"},
                        json={
                            "model": "kimi-2.5",
                            "messages": [
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": prompt}
                            ]
                        },
                        timeout=60.0
                    )
                    if response.status_code == 200:
                        self.circuit_breaker.record_success('opencode')
                        return response.json()['choices'][0]['message']['content']
                    else:
                        print(f"   ⚠️ OpenCode failed: {response.status_code}")
                        self.circuit_breaker.record_failure('opencode')
                        self.stats['opencode'] += 1
            except Exception as e:
                self.stats['opencode'] += 1
                self.circuit_breaker.record_failure('opencode')
                print(f"   ⚠️ OpenCode Exception: {e}")

        # 3. Try OpenRouter (Fallback 2) - FREE MODELS
        if self.openrouter_key and self.circuit_breaker.can_execute('openrouter'):
            free_models = [
                "deepseek/deepseek-v3:free",
                "qwen/qwen3-coder-32b:free",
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
                            self.circuit_breaker.record_success('openrouter')
                            return response.json()['choices'][0]['message']['content']
                        else:
                            print(f"   ⚠️ OpenRouter {model_name} failed: {response.status_code}")
                except Exception as e:
                    self.stats['openrouter'] += 1
                    print(f"   ⚠️ OpenRouter {model_name} Exception: {e}")
            
            self.circuit_breaker.record_failure('openrouter')

        # 4. Try Zhipu (Fallback 3)
        if self.zhipu_key and self.circuit_breaker.can_execute('zhipu'):
            try:
                print("   🔗 Router: Trying Zhipu (GLM-4.7-Flash)...")
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                        headers={"Authorization": f"Bearer {self.zhipu_key}"},
                        json={
                            "model": "glm-4.7-flash",
                            "messages": [
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": prompt}
                            ]
                        },
                        timeout=30.0
                    )
                    if response.status_code == 200:
                        self.circuit_breaker.record_success('zhipu')
                        return response.json()['choices'][0]['message']['content']
                    else:
                        print(f"   ⚠️ Zhipu failed: {response.status_code}")
                        self.circuit_breaker.record_failure('zhipu')
            except Exception as e:
                self.stats['zhipu'] += 1
                self.circuit_breaker.record_failure('zhipu')
                print(f"   ⚠️ Zhipu Router Exception: {e}")

        # 5. Final Fallback: OpenAI GPT-4o-mini
        if self.openai_key and self.circuit_breaker.can_execute('openai'):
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
                        self.circuit_breaker.record_success('openai')
                        return response.json()['choices'][0]['message']['content']
                    else:
                        print(f"   ⚠️ OpenAI failed: {response.status_code} - {response.text}")
                        self.circuit_breaker.record_failure('openai')
            except Exception as e:
                self.stats['openai'] += 1
                self.circuit_breaker.record_failure('openai')
                print(f"   ⚠️ OpenAI Exception: {e}")

        return "Error: All models in the router failed or keys are missing. Check your API balances."

    def get_stats(self) -> dict:
        """Get combined statistics from cache and circuit breaker"""
        return {
            "provider_errors": self.stats,
            "cache": self.cache.get_stats(),
            "circuit_breaker": self.circuit_breaker.get_status()
        }
