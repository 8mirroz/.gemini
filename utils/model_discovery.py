"""
Model Discovery System - Автоматическое обновление списка бесплатных моделей
через Perplexity API каждые 24 часа.

Версия: 1.0
Дата: 8 февраля 2026
"""

import asyncio
import json
import os
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime
import httpx


class ModelDiscovery:
    """Автоматическое обнаружение и обновление бесплатных AI моделей."""
    
    def __init__(self):
        self.perplexity_key = os.getenv('PERPLEXITY_API_KEY')
        self.openrouter_key = os.getenv('OPENROUTER_API_KEY')
        self.config_path = Path(__file__).parent.parent / 'config' / 'free_models.json'
        self.log_path = Path(__file__).parent.parent / 'config' / 'model_discovery.log'
    
    async def discover_openrouter_models(self) -> Dict[str, List[str]]:
        """
        Поиск актуальных бесплатных моделей OpenRouter через Perplexity.
        
        Returns:
            Dict с категориями моделей (coding, reasoning, general, etc.)
        """
        if not self.perplexity_key:
            print("⚠️ PERPLEXITY_API_KEY not set. Skipping discovery.")
            return {}
        
        query = """
        What are the currently available FREE AI models on OpenRouter.ai as of February 2026?
        I need:
        1. Complete list of model IDs in format 'provider/model-name:free'
        2. Categorize them by: coding, reasoning, general, agentic, creative, multimodal
        3. Only include models that are truly free (no credits required)
        
        Return as JSON with structure:
        {
          "coding": ["model1:free", "model2:free"],
          "reasoning": [...],
          ...
        }
        """
        
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    "https://api.perplexity.ai/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.perplexity_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": "sonar-pro",
                        "messages": [{"role": "user", "content": query}]
                    }
                )
                
                if response.status_code == 200:
                    result = response.json()
                    content = result['choices'][0]['message']['content']
                    
                    # Попытка извлечь JSON из ответа
                    models = self._extract_json_from_response(content)
                    if models:
                        self._log(f"✅ Discovered {sum(len(v) for v in models.values())} models from Perplexity")
                        return models
                    else:
                        self._log(f"⚠️ Failed to parse Perplexity response as JSON")
                        return {}
                else:
                    self._log(f"❌ Perplexity API error: {response.status_code}")
                    return {}
                    
        except Exception as e:
            self._log(f"❌ Discovery failed: {e}")
            return {}
    
    async def validate_model(self, model_id: str) -> bool:
        """
        Проверка доступности модели через OpenRouter API.
        
        Args:
            model_id: ID модели в формате 'provider/model:free'
        
        Returns:
            True если модель доступна, False иначе
        """
        if not self.openrouter_key:
            return False
        
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={"Authorization": f"Bearer {self.openrouter_key}"},
                    json={
                        "model": model_id,
                        "messages": [{"role": "user", "content": "test"}],
                        "max_tokens": 5
                    }
                )
                
                # 200 = success, 402 = no credits (but model exists), 404 = model not found
                if response.status_code in [200, 402]:
                    return True
                elif response.status_code == 404:
                    self._log(f"⚠️ Model not found: {model_id}")
                    return False
                else:
                    # Other errors - assume model exists but there's an issue
                    return True
                    
        except Exception as e:
            self._log(f"⚠️ Validation error for {model_id}: {e}")
            return False
    
    async def update_free_models_config(self, force_discovery: bool = False):
        """
        Обновление конфигурации бесплатных моделей.
        
        Args:
            force_discovery: Принудительное обновление через Perplexity (игнорируя кэш)
        """
        self._log("🔄 Starting model discovery...")
        
        # Загрузка текущей конфигурации
        current_config = self._load_current_config()
        
        # Проверка времени последнего обновления
        last_updated = current_config.get('last_updated', '')
        if not force_discovery and self._is_recent_update(last_updated):
            self._log(f"✅ Config is up-to-date (last update: {last_updated})")
            return
        
        # Обнаружение новых моделей через Perplexity
        discovered_models = await self.discover_openrouter_models()
        
        if discovered_models:
            # Валидация моделей (проверяем первую из каждой категории)
            validated_models = {}
            for category, models in discovered_models.items():
                if models:
                    # Проверяем только первую модель для экономии времени
                    if await self.validate_model(models[0]):
                        validated_models[category] = models
                        self._log(f"✅ Validated category '{category}': {len(models)} models")
                    else:
                        self._log(f"⚠️ Skipping category '{category}': validation failed")
            
            if validated_models:
                # Обновление конфигурации
                new_config = {
                    "last_updated": datetime.utcnow().isoformat() + "Z",
                    "update_source": "perplexity_discovery",
                    "openrouter": validated_models,
                    "opencode": current_config.get('opencode', {
                        "available": ["glm-4.7", "kimi-k2.5", "minimax-m2.1"]
                    }),
                    "metadata": {
                        "total_free_models": sum(len(v) for v in validated_models.values()),
                        "openrouter_limit": "50 requests/day (free tier)",
                        "opencode_limit": "Limited time free access for feedback"
                    }
                }
                
                self._save_config(new_config)
                self._log(f"✅ Config updated with {new_config['metadata']['total_free_models']} models")
            else:
                self._log("⚠️ No validated models found. Keeping current config.")
        else:
            self._log("⚠️ Discovery returned no models. Keeping current config.")
    
    def _load_current_config(self) -> Dict[str, Any]:
        """Загрузка текущей конфигурации."""
        try:
            if self.config_path.exists():
                with open(self.config_path, 'r') as f:
                    return json.load(f)
        except Exception as e:
            self._log(f"⚠️ Failed to load config: {e}")
        
        return {}
    
    def _save_config(self, config: Dict[str, Any]):
        """Сохранение конфигурации."""
        try:
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=2)
        except Exception as e:
            self._log(f"❌ Failed to save config: {e}")
    
    def _is_recent_update(self, last_updated: str) -> bool:
        """Проверка, было ли обновление недавно (< 24 часов)."""
        if not last_updated:
            return False
        
        try:
            last_update_time = datetime.fromisoformat(last_updated.replace('Z', '+00:00'))
            time_diff = datetime.utcnow() - last_update_time.replace(tzinfo=None)
            return time_diff.total_seconds() < 86400  # 24 hours
        except:
            return False
    
    def _extract_json_from_response(self, content: str) -> Optional[Dict[str, List[str]]]:
        """Извлечение JSON из ответа Perplexity."""
        try:
            # Попытка найти JSON блок в markdown
            if '```json' in content:
                json_start = content.find('```json') + 7
                json_end = content.find('```', json_start)
                json_str = content[json_start:json_end].strip()
            elif '{' in content and '}' in content:
                json_start = content.find('{')
                json_end = content.rfind('}') + 1
                json_str = content[json_start:json_end]
            else:
                return None
            
            return json.loads(json_str)
        except Exception as e:
            self._log(f"⚠️ JSON extraction failed: {e}")
            return None
    
    def _log(self, message: str):
        """Логирование с timestamp."""
        timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
        log_message = f"[{timestamp}] {message}"
        print(log_message)
        
        try:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_path, 'a') as f:
                f.write(log_message + '\n')
        except:
            pass


async def main():
    """CLI для тестирования Model Discovery."""
    import sys
    
    discovery = ModelDiscovery()
    
    if '--test' in sys.argv:
        print("🧪 Running test discovery...")
        await discovery.update_free_models_config(force_discovery=True)
    else:
        print("🔄 Running scheduled discovery...")
        await discovery.update_free_models_config(force_discovery=False)


if __name__ == '__main__':
    asyncio.run(main())
