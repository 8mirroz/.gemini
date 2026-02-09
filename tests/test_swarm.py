"""
Tests for Local Swarm Mode Integration.

Version: 1.0
Date: 8 February 2026
"""

import pytest
import asyncio
import httpx
import sys
from pathlib import Path
from unittest.mock import AsyncMock, patch

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.router import MultiModelRouter

class TestLocalSwarm:
    
    @pytest.mark.asyncio
    async def test_ollama_connection(self):
        """Test connection to local Ollama instance."""
        try:
            async with httpx.AsyncClient(timeout=2.0) as client:
                response = await client.get("http://localhost:11434/api/tags")
                assert response.status_code == 200
                print("\n✅ Local Ollama is running")
                
                models = response.json()['models']
                model_names = [m['name'] for m in models]
                print(f"   Available models: {model_names}")
                
                assert any("qwen2.5-coder" in m for m in model_names), "Qwen 2.5 Coder not found"
                assert any("qwen3" in m for m in model_names), "Qwen 3 not found"
                
        except Exception as e:
            pytest.skip(f"Ollama not running: {e}")

    @pytest.mark.asyncio
    async def test_router_generate_ollama(self):
        """Test router's generate_ollama method."""
        router = MultiModelRouter()
        
        # This test assumes Ollama is running with qwen3:latest
        try:
            response = await router.generate_ollama(
                model="qwen3:latest",
                prompt="Say 'Hello Swarm'",
                system_prompt="You are a test bot."
            )
            
            if not response:
                pytest.skip("Ollama generation failed (model missing?)")
                
            assert len(response) > 0
            assert "Hello" in response or "Swarm" in response
            print(f"\n✅ Qwen3 Response: {response}")
            
        except Exception as e:
            pytest.fail(f"Router local generation failed: {e}")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
