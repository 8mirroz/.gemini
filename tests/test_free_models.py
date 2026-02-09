"""
Тесты для проверки доступности бесплатных моделей OpenRouter.

Версия: 1.0
Дата: 8 февраля 2026
"""

import pytest
import asyncio
import os
import httpx
import json
from pathlib import Path


class TestFreeModels:
    """Тесты для бесплатных моделей."""
    
    @pytest.fixture
    def openrouter_key(self):
        """Получение OpenRouter API key из .env."""
        from dotenv import load_dotenv
        load_dotenv(Path(__file__).parent.parent / '.env')
        key = os.getenv('OPENROUTER_API_KEY')
        if not key:
            pytest.skip("OPENROUTER_API_KEY not set")
        return key
    
    @pytest.fixture
    def free_models_config(self):
        """Загрузка конфигурации бесплатных моделей."""
        config_path = Path(__file__).parent.parent / 'config' / 'free_models.json'
        if not config_path.exists():
            pytest.skip("free_models.json not found")
        
        with open(config_path, 'r') as f:
            return json.load(f)
    
    @pytest.mark.asyncio
    async def test_openrouter_api_access(self, openrouter_key):
        """Проверка доступа к OpenRouter API."""
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(
                "https://openrouter.ai/api/v1/models",
                headers={"Authorization": f"Bearer {openrouter_key}"}
            )
            
            assert response.status_code == 200, f"API access failed: {response.status_code}"
            data = response.json()
            assert 'data' in data, "Invalid API response format"
    
    @pytest.mark.asyncio
    async def test_coding_model_availability(self, openrouter_key, free_models_config):
        """Проверка доступности хотя бы одной coding модели."""
        coding_models = free_models_config.get('openrouter', {}).get('coding', [])
        assert len(coding_models) > 0, "No coding models in config"
        
        # Тестируем первую модель
        model_id = coding_models[0]
        
        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {openrouter_key}"},
                json={
                    "model": model_id,
                    "messages": [{"role": "user", "content": "test"}],
                    "max_tokens": 5
                }
            )
            
            # 200 = success, 402 = no credits (but model exists)
            assert response.status_code in [200, 402], \
                f"Model {model_id} not available: {response.status_code}"
    
    @pytest.mark.asyncio
    async def test_reasoning_model_availability(self, openrouter_key, free_models_config):
        """Проверка доступности хотя бы одной reasoning модели."""
        reasoning_models = free_models_config.get('openrouter', {}).get('reasoning', [])
        assert len(reasoning_models) > 0, "No reasoning models in config"
        
        model_id = reasoning_models[0]
        
        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {openrouter_key}"},
                json={
                    "model": model_id,
                    "messages": [{"role": "user", "content": "test"}],
                    "max_tokens": 5
                }
            )
            
            assert response.status_code in [200, 402], \
                f"Model {model_id} not available: {response.status_code}"
    
    def test_config_structure(self, free_models_config):
        """Проверка структуры конфигурации."""
        assert 'openrouter' in free_models_config, "Missing 'openrouter' key"
        assert 'last_updated' in free_models_config, "Missing 'last_updated' key"
        
        openrouter = free_models_config['openrouter']
        assert isinstance(openrouter, dict), "openrouter should be a dict"
        
        # Проверка наличия основных категорий
        expected_categories = ['coding', 'reasoning', 'general']
        for category in expected_categories:
            assert category in openrouter, f"Missing category: {category}"
            assert isinstance(openrouter[category], list), \
                f"Category {category} should be a list"
    
    def test_model_id_format(self, free_models_config):
        """Проверка формата model IDs."""
        openrouter = free_models_config.get('openrouter', {})
        
        for category, models in openrouter.items():
            for model_id in models:
                # Проверка формата: provider/model:free или provider/model
                assert '/' in model_id, \
                    f"Invalid model ID format: {model_id} (missing '/')"
                
                # Проверка, что это бесплатная модель
                assert ':free' in model_id or 'free' in model_id.lower(), \
                    f"Model {model_id} doesn't appear to be free"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
