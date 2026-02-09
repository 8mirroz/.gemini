import asyncio
import os
import httpx
from agents.base import BaseAgent

class KimiAgent(BaseAgent):
    """Kimi k2.5 Agent for UI and Design with fallback"""
    
    async def design_ui(self, task: str, fallback_model: BaseAgent = None) -> str:
        print("   🎨 Kimi k2.5: Designing high-fidelity UI...")
        try:
            # Use kimi-cli in print mode with yolo (auto-approve) 
            proc = await asyncio.create_subprocess_exec(
                '/Users/user/.local/bin/kimi',
                '--print', '--yolo',
                '-p', f"Generate premium React/CSS UI code for: {task}. Output only code, no explanations.",
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            try:
                stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=60.0)
            except asyncio.TimeoutError:
                proc.kill()
                raise Exception("Kimi timeout (60s)")
            
            output = stdout.decode().strip()
            error_patterns = ['LLM not set', 'Error:', 'Exception', 'not configured', 'TurnBegin(']
            if any(err in output for err in error_patterns):
                raise Exception(f"Kimi error: {output[:120]}")
            if output and len(output) > 50:
                return output
            else:
                raise Exception(f"Empty Kimi response")
                
        except Exception as e:
            print(f"   ⚠️ Kimi failed: {e}. Falling back...")
            if fallback_model:
                prompt = f"Generate premium React/CSS UI code for: {task}. Output only code."
                return await fallback_model.generate_text(prompt)
            return f"// Kimi Error: {e}\n// Fallback unavailable"

class OpenCodeAgent(BaseAgent):
    """OpenCode Multi-Agent for efficient coding with fallback"""
    
    async def execute_agentic_task(self, task: str, fallback_model: BaseAgent = None) -> str:
        print("   🤖 OpenCode: Running multi-agent coding session...")
        try:
            proc = await asyncio.create_subprocess_exec(
                '/Users/user/.opencode/bin/opencode',
                '--prompt', task,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            try:
                stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=120.0)
            except asyncio.TimeoutError:
                proc.kill()
                raise Exception("OpenCode timeout (120s)")
            
            output = stdout.decode().strip()
            if output and len(output) > 20:
                return output
            else:
                raise Exception(f"Empty OpenCode response")
                
        except Exception as e:
            print(f"   ⚠️ OpenCode failed: {e}. Falling back...")
            if fallback_model:
                prompt = f"Write Python code for: {task}. Output only code."
                return await fallback_model.generate_text(prompt)
            return f"# OpenCode Error: {e}\n# Fallback unavailable"

class ZhipuAgent(BaseAgent):
    """Zhipu AI (BigModel.ai) GLM-4 Agent for Deep Reasoning"""
    
    def __init__(self, model_name='glm-4-flash'):
        super().__init__(model_name)
        self.api_key = os.getenv('ZHIPU_API_KEY')
        self.endpoint = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    async def generate_text(self, prompt: str, system_prompt: str = "You are a senior AI engineer.") -> str:
        if not self.api_key:
            return "Zhipu API Key missing."
            
        try:
            async with httpx.AsyncClient() as client:
                payload = {
                    "model": self.model_name,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": prompt}
                    ]
                }
                
                response = await client.post(
                    self.endpoint,
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json"
                    },
                    json=payload,
                    timeout=60.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return data['choices'][0]['message']['content']
                else:
                    return f"Zhipu Error: {response.status_code}"
        except Exception as e:
            return f"Zhipu Exception: {e}"
