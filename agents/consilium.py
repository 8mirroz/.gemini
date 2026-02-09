import asyncio
from typing import Dict, Optional, List
from agents.base import BaseAgent

class ConsiliumAgent:
    """Board of Agents for Consensus (Gemini + Kimi + Zhipu)"""
    
    def __init__(self, orchestrator):
        self.orch = orchestrator

    async def deliberate(self, task: str, context: Optional[Dict] = None) -> str:
        print("   🤝 Consilium: Agents are deliberating...")
        
        # Parallel execution using Router
        tasks = [
            self.orch.router.generate(f"Solve: {task}. Output code only.", 
                                      system_prompt="You are a senior Gemini Architect."),
            self.orch.router.generate(f"Solve: {task}. Output code only.", 
                                      system_prompt="You are a meticulous GLM-4 Auditor. Aim for SOLID principles."),
        ]
        
        # Add Kimi for UI tasks
        if "ui" in task.lower():
            tasks.append(self.orch.kimi.design_ui(task, fallback_model=self.orch.codegen))
            
        results = await asyncio.gather(*tasks, return_exceptions=True)
        valid_results = [r for r in results if isinstance(r, str) and len(r) > 20]
        
        if not valid_results:
            return "Consilium failed to reach a consensus."
            
        all_solutions = "\n".join([f"--- Solution {i+1} ---\n{res}" for i, res in enumerate(valid_results)])
        if len(all_solutions) > 3000:
            print(f"   ✂️  Consilium context too large. Compressing...")
            all_solutions = await self.orch.compressor.compress(all_solutions)

        merge_prompt = f"Tasks: {task}\n\nProposed Solutions:\n{all_solutions}\n\nPick the best or merge into one perfect implementation. Output ONLY code."
        return await self.orch.router.generate(merge_prompt, system_prompt="You are the Chief Justice of the AI Consilium.")
