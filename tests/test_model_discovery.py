"""
Тесты для Model Discovery System.

Версия: 1.0
Дата: 8 февраля 2026
"""

import pytest
import asyncio
import json
from pathlib import Path
from unittest.mock import Mock, patch, AsyncMock
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.model_discovery import ModelDiscovery


class TestModelDiscovery:
    """Тесты для системы обнаружения моделей."""
    
    @pytest.fixture
    def discovery(self):
        """Создание экземпляра ModelDiscovery."""
        return ModelDiscovery()
    
    @pytest.fixture
    def mock_perplexity_response(self):
        """Мок ответа от Perplexity API."""
        return {
            "choices": [{
                "message": {
                    "content": '''Here are the free models:
```json
{
  "coding": ["qwen/qwen3-coder-480b-a35b:free", "pony-alpha:free"],
  "reasoning": ["deepseek/deepseek-r1-0528:free"],
  "general": ["meta-llama/llama-3.3-70b-instruct:free"]
}
```'''
                }
            }]
        }
    
    def test_load_current_config(self, discovery):
        """Проверка загрузки текущей конфигурации."""
        config = discovery._load_current_config()
        
        # Если файл существует, должен быть dict
        if discovery.config_path.exists():
            assert isinstance(config, dict)
        else:
            assert config == {}
    
    def test_extract_json_from_response(self, discovery):
        """Проверка извлечения JSON из ответа."""
        # Тест с markdown блоком
        content_with_markdown = '''Here is the data:
```json
{"coding": ["model1:free"], "reasoning": ["model2:free"]}
```
Some other text.'''
        
        result = discovery._extract_json_from_response(content_with_markdown)
        assert result is not None
        assert 'coding' in result
        assert 'reasoning' in result
        
        # Тест с чистым JSON
        content_with_json = '{"coding": ["model1:free"]}'
        result = discovery._extract_json_from_response(content_with_json)
        assert result is not None
        assert 'coding' in result
    
    def test_is_recent_update(self, discovery):
        """Проверка определения недавнего обновления."""
        from datetime import datetime, timedelta
        
        # Недавнее обновление (1 час назад)
        recent = (datetime.utcnow() - timedelta(hours=1)).isoformat() + 'Z'
        assert discovery._is_recent_update(recent) is True
        
        # Старое обновление (25 часов назад)
        old = (datetime.utcnow() - timedelta(hours=25)).isoformat() + 'Z'
        assert discovery._is_recent_update(old) is False
        
        # Пустая строка
        assert discovery._is_recent_update('') is False
    
    @pytest.mark.asyncio
    @patch('httpx.AsyncClient')
    async def test_discover_openrouter_models(self, mock_client, discovery, mock_perplexity_response):
        """Проверка обнаружения моделей через Perplexity."""
        # Мок HTTP клиента
        mock_response = AsyncMock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_perplexity_response
        
        mock_client_instance = AsyncMock()
        mock_client_instance.post.return_value = mock_response
        mock_client.return_value.__aenter__.return_value = mock_client_instance
        
        # Установка API key для теста
        import os
        os.environ['PERPLEXITY_API_KEY'] = 'test_key'
        discovery.perplexity_key = 'test_key'
        
        result = await discovery.discover_openrouter_models()
        
        assert isinstance(result, dict)
        assert 'coding' in result
        assert 'reasoning' in result
        assert len(result['coding']) > 0
    
    @pytest.mark.asyncio
    @patch('httpx.AsyncClient')
    async def test_validate_model_success(self, mock_client, discovery):
        """Проверка валидации модели (успех)."""
        # Мок успешного ответа
        mock_response = AsyncMock()
        mock_response.status_code = 200
        
        mock_client_instance = AsyncMock()
        mock_client_instance.post.return_value = mock_response
        mock_client.return_value.__aenter__.return_value = mock_client_instance
        
        import os
        os.environ['OPENROUTER_API_KEY'] = 'test_key'
        discovery.openrouter_key = 'test_key'
        
        result = await discovery.validate_model("test/model:free")
        assert result is True
    
    @pytest.mark.asyncio
    @patch('httpx.AsyncClient')
    async def test_validate_model_not_found(self, mock_client, discovery):
        """Проверка валидации модели (не найдена)."""
        # Мок ответа 404
        mock_response = AsyncMock()
        mock_response.status_code = 404
        
        mock_client_instance = AsyncMock()
        mock_client_instance.post.return_value = mock_response
        mock_client.return_value.__aenter__.return_value = mock_client_instance
        
        import os
        os.environ['OPENROUTER_API_KEY'] = 'test_key'
        discovery.openrouter_key = 'test_key'
        
        result = await discovery.validate_model("invalid/model:free")
        assert result is False


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
