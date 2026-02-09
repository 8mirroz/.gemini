import asyncio
import os
import sys

# Add toolkit to path
sys.path.append(os.path.expanduser("~/.gemini/antigravity/toolkit"))

from utils.router import MultiModelRouter

async def test_router():
    router = MultiModelRouter()
    print(f"Router mode: {router.mode}, eco: {router.eco_level}")
    
    # Force eco3 to test local fallback
    router.mode = 'economy'
    router.is_economy = True
    router.eco_level = 'eco3'
    
    prompt = "Say 'Test OK' if you are working."
    print("Testing local fallback...")
    res = await router.generate(prompt)
    print(f"Result: {res}")

if __name__ == "__main__":
    asyncio.run(test_router())
