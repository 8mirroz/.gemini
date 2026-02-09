import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.append("/Users/user/.gemini")

from antigravity.neo.conductor import Conductor, Task
from antigravity.neo.config import config
from antigravity.neo.router import Router

def test_codez_workflow():
    print("🚀 Testing Codez Integration Workflow...")
    
    # 1. Verify Configuration
    print("1. Checking Config...")
    codez_model = config.get_model("codez")
    assert codez_model == "gpt-5.3-codez", f"Expected gpt-5.3-codez, got {codez_model}"
    print("   ✅ Config: OK")
    
    # 2. Verify Router
    print("2. Checking Router...")
    router = Router(config)
    assert "gpt-5.3-codez" in router.routes["coding"], "Router missing codez in coding route"
    print("   ✅ Router: OK")
    
    # 3. Verify Conductor Execution (Mocked CLI)
    print("3. Checking Conductor Execution...")
    conductor = Conductor()
    
    # Create a dummy task
    task = Task(description="Write a Python hello world script", task_type="codez") # Force codez routing via type or logic
    
    # Mock the subprocess.run in CodezClient
    with patch("subprocess.run") as mock_run:
        # Mock success response
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout="print('Hello World from Codez')",
            stderr=""
        )
        
        # Determine model
        model = config.get_model(task.task_type)
        print(f"   Routing task '{task.description}' to {model}")
        
        # Execute manually to test logic inside _execute_task (which is protected/internal in Conductor)
        # We need to simulate the execution flow. 
        # Since _execute_task is internal, we can test CodezClient directly or access private method.
        # Let's test client directly first.
        
        print("   Testing Client Directly...")
        response = conductor.codez.generate(task.description)
        assert response["status"] == "success"
        assert "Hello World" in response["content"]
        print("   ✅ Client Mock: OK")
        
        # Now fail condition
        mock_run.return_value = MagicMock(returncode=1, stderr="API Key invalid")
        response_fail = conductor.codez.generate(task.description)
        assert "error" in response_fail
        print("   ✅ Client Error Handling: OK")

    print("\n🎉 All Codez Integration Tests Passed!")

if __name__ == "__main__":
    test_codez_workflow()
