"""
Multi-Model Router with Semantic Cache and Circuit Breaker
"""

import os
import asyncio
import httpx
import json
import time
from typing import Optional, List
import google.generativeai as genai


from utils.cache import SemanticCache, RouterCircuitBreaker


class MultiModelRouter:
    """
    Smart router for avoiding rate limits and ensuring stability.
    Supports granular economy levels: eco1, eco2, eco3.
    """
    
    def __init__(self):
        self.gemini_key = os.getenv('GEMINI_API_KEY')
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.openrouter_key = os.getenv('OPENROUTER_API_KEY')
        self.zhipu_key = os.getenv('ZHIPU_API_KEY')
        self.opencode_key = os.getenv('OPENCODE_API_KEY')
        
        # Economy Settings
        self.mode = os.getenv('ANTIGRAVITY_MODE', 'standard')
        self.eco_level = os.getenv('ANTIGRAVITY_ECO_MODE', 'eco1')
        self.is_economy = self.mode == 'economy'
        
        # Local Model Config
        self.local_url = os.getenv('LOCAL_MODEL_URL', 'http://localhost:11434/api/generate')
        self.local_model = os.getenv('LOCAL_MODEL_NAME', 'qwen2.5-coder:7b')
        
        # Proxy Configuration
        self.proxy = os.getenv('GLOBAL_HTTP_PROXY') or os.getenv('HTTP_PROXY')
        self.proxy_mounts = {"all://": self.proxy} if self.proxy else None
        
        # Cost Table (Price per 1M tokens - blended avg for estimate)
        self.COST_TABLE = {
            'gemini-2.0-flash': 0.10,
            'gemini-1.5-flash': 0.05,
            'gpt-4o-mini': 0.15,
            'kimi-2.5': 0.00,  # Free via OpenCode
            'local': 0.00,
            'free-openrouter': 0.00
        }
        
        self.session_stats = {
            'total_tokens': 0,
            'total_cost': 0.0,
            'saved_money': 0.0,  # Money saved compared to using 'norm' (Gemini 2.0)
            'total_actions': 0
        }
        
        self.last_model_used = "unknown"
        self.stats = {'gemini': 0, 'openrouter': 0, 'zhipu': 0, 'openai': 0, 'opencode': 0, 'local': 0}
        
        if self.gemini_key:
            genai.configure(api_key=self.gemini_key)
            model_name = 'gemini-1.5-flash' if self.is_economy else 'gemini-2.0-flash'
            self.gemini_model = genai.GenerativeModel(model_name)
        else:
            self.gemini_model = None
        
        self.cache = SemanticCache(max_size=500, ttl_seconds=3600)
        self.circuit_breaker = RouterCircuitBreaker(failure_threshold=3, recovery_timeout=60)

    async def generate(self, prompt: str, system_prompt: str = "You are a helpful assistant.", priority_providers: Optional[List[str]] = None) -> str:
        # Update Widget: Start
        self._update_widget(status="Generating...", last_model="Thinking")
        
        cached = self.cache.get(prompt, system_prompt)
        if cached:
            print("   ⚡ Cache HIT")
            self._update_widget(status="Idle", last_model="Cache HIT")
            return cached
        
        response = None
        self.last_model_used = "unknown"
        
        try:
            if priority_providers:
                response = await self._try_sequence(priority_providers, prompt, system_prompt)
            elif self.is_economy:
                response = await self._generate_economy(prompt, system_prompt)
            else:
                response = await self._generate_with_fallback(prompt, system_prompt)
        except Exception as e:
            print(f"   ⚠️ Primary path failed: {e}. Attempting auto-fallback to Economy...")
            response = await self._generate_economy(prompt, system_prompt)
            
        if response and not response.startswith("Error:"):
            self.cache.set(prompt, response, system_prompt, model="router")
            # Estimate tokens simple way (chars/4)
            tokens = len(prompt + response) // 4
            self._update_usage(tokens, self.last_model_used)
        
        # Update Widget: Done
        self._update_widget(status="Idle", last_model=self.last_model_used)
        return response

    def _update_usage(self, tokens: int, model_key: str):
        price_per_1m = self.COST_TABLE.get(model_key, 0.0)
        cost = (tokens / 1_000_000) * price_per_1m
        
        # Norm-based cost for 'Saved Money' calculation
        norm_price = self.COST_TABLE['gemini-2.0-flash']
        potential_cost = (tokens / 1_000_000) * norm_price
        
        self.session_stats['total_tokens'] += tokens
        self.session_stats['total_cost'] += cost
        self.session_stats['saved_money'] += max(0, potential_cost - cost)
        self.session_stats['total_actions'] += 1

    def _update_widget(self, status: str, last_model: str):
        try:
            stats_content = {
                "mode": self.mode,
                "eco_level": self.eco_level,
                "status": status,
                "last_model": last_model,
                "session_cost": self.session_stats['total_cost'],
                "saved_money": self.session_stats['saved_money'],
                "total_tokens": self.session_stats['total_tokens'],
                "total_actions": self.session_stats['total_actions'],
                "timestamp": time.time()
            }
            monitor_path = os.path.expanduser("~/.gemini/antigravity/monitor_stats.json")
            os.makedirs(os.path.dirname(monitor_path), exist_ok=True)
            with open(monitor_path, 'w') as f:
                json.dump(stats_content, f)
        except Exception as e:
            print(f"Widget update failed: {e}")

    async def _generate_economy(self, prompt: str, system_prompt: str) -> str:
        """Economy logic based on eco_level"""
        print(f"   💡 Router: {self.eco_level.upper()} Mode")
        
        if self.eco_level == 'eco3':
            res = await self._try_local_model(prompt, system_prompt)
            if res: return res
            return await self._try_sequence(['opencode', 'openrouter', 'zhipu'], prompt, system_prompt)
        
        elif self.eco_level == 'eco2':
            return await self._try_sequence(['opencode', 'openrouter', 'zhipu'], prompt, system_prompt)
        
        else: # eco1
            return await self._try_sequence(['opencode', 'openrouter', 'zhipu', 'gemini'], prompt, system_prompt)

    async def _try_sequence(self, providers: List[str], prompt: str, system_prompt: str) -> str:
        for p in providers:
            res = await self._try_provider(p, prompt, system_prompt)
            if res: return res
        return "Error: All selected providers failed."

    async def _try_local_model(self, prompt: str, system_prompt: str) -> Optional[str]:
        # Priority list for local models
        local_models = ["qwen3", "qwen3:latest", self.local_model]
        
        for model in local_models:
            try:
                print(f"   🏠 Router: Trying Local ({model})...")
                async with httpx.AsyncClient(timeout=120.0) as client:
                    response = await client.post(self.local_url, json={
                        "model": model, 
                        "prompt": f"{system_prompt}\n\n{prompt}", 
                        "stream": False
                    })
                    if response.status_code == 200:
                        res_text = response.json().get('response', '')
                        if res_text:
                            return res_text
            except Exception as e:
                print(f"   ⚠️ Local ({model}) Error: {e}")
                continue
        
        self.stats['local'] += 1
        return None

    async def _try_provider(self, provider: str, prompt: str, system_prompt: str) -> Optional[str]:
        if provider == 'gemini':
            if not self.gemini_model or not self.circuit_breaker.can_execute('gemini'): return None
            try:
                print("   🔗 Router: Trying Gemini...")
                res = await self.gemini_model.generate_content_async(f"{system_prompt}\n\n{prompt}")
                if res.text: 
                    self.last_model_used = self.gemini_model.model_name
                    return res.text
            except Exception as e:
                print(f"   ⚠️ Gemini Error: {e}")
                self.circuit_breaker.record_failure('gemini')
        
        elif provider == 'opencode':
            if not self.opencode_key or not self.circuit_breaker.can_execute('opencode'): return None
            try:
                print("   🔗 Router: Trying OpenCode...")
                async with httpx.AsyncClient(mounts=self.proxy_mounts) as client:
                    resp = await client.post("https://api.opencode.ai/v1/chat/completions",
                        headers={"Authorization": f"Bearer {self.opencode_key}"},
                        json={"model": "kimi-2.5", "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]}, 
                        timeout=60.0)
                    if resp.status_code == 200: 
                        self.last_model_used = "kimi-2.5"
                        return resp.json()['choices'][0]['message']['content']
            except: self.circuit_breaker.record_failure('opencode')

        elif provider == 'openrouter':
            if not self.openrouter_key or not self.circuit_breaker.can_execute('openrouter'): return None
            for m in ["qwen/qwen3-coder-480b-a35b:free", "deepseek/deepseek-r1:free"]:
                try:
                    print(f"   🔗 Router: Trying OpenRouter ({m})...")
                    async with httpx.AsyncClient(mounts=self.proxy_mounts) as client:
                        resp = await client.post("https://openrouter.ai/api/v1/chat/completions",
                            headers={"Authorization": f"Bearer {self.openrouter_key}"},
                            json={"model": m, "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]}, timeout=30.0)
                        if resp.status_code == 200: 
                            self.last_model_used = f"free:{m.split('/')[-1] if '/' in m else m}"
                            return resp.json()['choices'][0]['message']['content']
                except: pass
            self.circuit_breaker.record_failure('openrouter')

        elif provider == 'zhipu':
            if not self.zhipu_key or not self.circuit_breaker.can_execute('zhipu'): return None
            try:
                print("   🔗 Router: Trying Zhipu...")
                async with httpx.AsyncClient(mounts=self.proxy_mounts) as client:
                    resp = await client.post("https://open.bigmodel.cn/api/paas/v4/chat/completions",
                        headers={"Authorization": f"Bearer {self.zhipu_key}"},
                        json={"model": "glm-4-flash", "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]}, timeout=30.0)
                    if resp.status_code == 200: return resp.json()['choices'][0]['message']['content']
            except: self.circuit_breaker.record_failure('zhipu')
        return None

    async def _generate_with_fallback(self, prompt: str, system_prompt: str) -> str:
        # Standard fallback chain
        for p in ['gemini', 'opencode', 'openrouter', 'zhipu', 'openai']:
            if p == 'openai' and self.openai_key:
                try:
                    print("   🔗 Router: Trying OpenAI...")
                    async with httpx.AsyncClient(mounts=self.proxy_mounts) as client:
                        resp = await client.post("https://api.openai.com/v1/chat/completions",
                            headers={"Authorization": f"Bearer {self.openai_key}"},
                            json={"model": "gpt-4o-mini", "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}]}, timeout=30.0)
                        if resp.status_code == 200: return resp.json()['choices'][0]['message']['content']
                except: pass
            else:
                res = await self._try_provider(p, prompt, system_prompt)
                if res: return res
        return "Error: All models failed."

    def get_stats(self) -> dict:
        return {"provider_errors": self.stats, "cache": self.cache.get_stats(), "circuit_breaker": self.circuit_breaker.get_status()}
