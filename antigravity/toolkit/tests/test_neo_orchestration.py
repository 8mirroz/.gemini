import asyncio
import os
import sys
from pathlib import Path

# Add toolkit to path
sys.path.append(str(Path(__file__).parent.parent / 'antigravity' / 'toolkit'))

# Load .env
from dotenv import load_dotenv
env_path = Path(__file__).parent.parent.parent.parent / '.env'
load_dotenv(dotenv_path=env_path)
print(f"DEBUG: Loading .env from {env_path}")
print(f"DEBUG: GEMINI_API_KEY present: {bool(os.getenv('GEMINI_API_KEY'))}")

from agents.orchestrator import Orchestrator

async def test_neo_platforms():
    print("🚀 Testing Neo Swarm Multi-Platform Support...")
    orch = Orchestrator(enable_minimal_loop=False, enable_context_builder=False, enable_auditor=False)
    
    test_cases = [
        {"task": "Create a Godot 4 player script", "platform": "godot"},
        {"task": "Write an Arduino blink program", "platform": "hardware"},
        {"task": "Create a Solidity ERC-20 token", "platform": "blockchain"}
    ]
    
    for case in test_cases:
        print(f"\n--- Testing Platform: {case['platform']} ---")
        result = await orch.execute(case['task'], context={"platform": case['platform'], "mode": "swarm"})
        code = result['code']
        print(f"Result Snippet: {code[:100]}...")
        
        # Basic validation
        if case['platform'] == 'godot':
            assert "extends" in code.lower() or "func" in code.lower()
        elif case['platform'] == 'hardware':
            assert "setup" in code.lower() or "loop" in code.lower()
        elif case['platform'] == 'blockchain':
            assert "contract" in code.lower() or "solidity" in code.lower()

    print("\n✅ All Neo platform tests passed!")

if __name__ == "__main__":
    asyncio.run(test_neo_platforms())
