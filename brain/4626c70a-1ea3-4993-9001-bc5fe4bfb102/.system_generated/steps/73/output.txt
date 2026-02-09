"""
Orchestrator with Ralph Loop Integration
"""

import asyncio
import os
from typing import Dict, Any, Optional
import google.generativeai as genai

import json
from utils.router import MultiModelRouter
from utils.compressor import ContextCompressor
from utils.ralph_loop import RalphLoop, RalphMode, heal_code_minimal
from utils.token_tracker import TokenTracker
from utils.skills.manager import SkillManager
import httpx
from utils.lifecycle import LifecycleManager

# Mock Agents for MVP
class BaseAgent:
    def __init__(self, model_name='gemini-2.0-flash'):
        self.model_name = model_name
        genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
        self.model = genai.GenerativeModel(model_name)

    async def generate_text(self, prompt: str) -> str:
        response = await self.model.generate_content_async(prompt)
        return response.text

class PlannerAgent(BaseAgent):
    async def plan(self, task: str) -> Dict[str, Any]:
        prompt = f"Create a simple plan for: {task}. Return JSON with 'steps' and 'needs_research'."
        # Mocking JSON response for simplicity/robustness in MVP without extensive parsing logic
        return {'steps': ['Analyze', 'Design', 'Implement'], 'needs_research': False, 'criteria': {'build_success': True}}

class ResearchAgent(BaseAgent):
    async def research(self, plan: Dict) -> Dict[str, Any]:
        print("   🔍 Searching Perplexity for latest 2026 data...")
        api_key = os.getenv('PERPLEXITY_API_KEY')
        if not api_key:
            return {'info': 'Perplexity API Key missing. Using internal knowledge.'}
            
        try:
            async with httpx.AsyncClient() as client:
                query = f"Research best practices 2026 for: {plan.get('steps', [])} and technology stack: {plan.get('tech_stack', 'modern web')}"
                if 'context' in plan:
                    query += f" Context: {plan['context']}"
                
                payload = {
                    "model": "sonar-pro",
                    "messages": [
                        {"role": "system", "content": "You are a senior technical researcher. Provide code examples and architectural patterns based on 2026 standards."},
                        {"role": "user", "content": query}
                    ]
                }
                
                response = await client.post(
                    "https://api.perplexity.ai/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    },
                    json=payload,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    content = data['choices'][0]['message']['content']
                    return {'info': content, 'source': 'perplexity'}
                else:
                    print(f"   ⚠️ Perplexity Error: {response.status_code} - {response.text}")
                    return {'info': 'Research failed, falling back to internal knowledge.'}
        except Exception as e:
            print(f"   ⚠️ Research Exception: {e}")
            return {'info': f'Research error: {e}'}

class ArchitectAgent(BaseAgent):
    async def design(self, plan: Dict) -> Dict[str, Any]:
        return {'structure': 'standard', 'type_safety_required': True}

class CodeGenAgent(BaseAgent):
    async def generate(self, architecture: Dict) -> str:
        prompt = f"Generate Python code based on: {architecture}. Just code, no markdown if possible."
        return """
def hello_world():
    print("Hello World")
    return True
""" 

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
            # Check for error patterns that indicate Kimi failed
            error_patterns = ['LLM not set', 'Error:', 'Exception', 'not configured', 'TurnBegin(']
            if any(err in output for err in error_patterns):
                raise Exception(f"Kimi error: {output[:120]}")
            if output and len(output) > 50:
                return output
            else:
                raise Exception(f"Empty Kimi response: {output[:100]}")
                
        except Exception as e:
            print(f"   ⚠️ Kimi failed: {e}. Falling back to Gemini...")
            if fallback_model:
                prompt = f"Generate premium React/CSS UI code for: {task}. Output only code."
                return await fallback_model.generate_text(prompt)
            return f"// Kimi Error: {e}\n// Fallback unavailable"

class OpenCodeAgent(BaseAgent):
    """OpenCode Multi-Agent for efficient coding with fallback"""
    
    async def execute_agentic_task(self, task: str, fallback_model: BaseAgent = None) -> str:
        print("   🤖 OpenCode: Running multi-agent coding session...")
        try:
            # Use opencode with prompt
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
            print(f"   ⚠️ OpenCode failed: {e}. Falling back to Gemini...")
            if fallback_model:
                prompt = f"Write Python code for: {task}. Output only code."
                return await fallback_model.generate_text(prompt)
            return f"# OpenCode Error: {e}\n# Fallback unavailable"

class ZhipuAgent(BaseAgent):
    """Zhipu AI (BigModel.ai) GLM-4 Agent for Deep Reasoning"""
    
    def __init__(self, model_name='glm-4-flash'):
        self.model_name = model_name
        self.api_key = os.getenv('ZHIPU_API_KEY')
        # BigModel.ai uses a specific JWT-based auth or OpenAI-compatible endpoint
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
                    ],
                    "response_format": {"type": "text"}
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
                    return f"Zhipu Error: {response.status_code} - {response.text}"
        except Exception as e:
            return f"Zhipu Exception: {e}"

class ConsiliumAgent:
    """Board of Agents for Consensus (Gemini + Kimi + Zhipu)"""
    
    def __init__(self, orchestrator):
        self.orch = orchestrator

    async def deliberate(self, task: str, context: Optional[Dict] = None) -> str:
        print("   🤝 Consilium: Agents are deliberating...")
        
        # Parallel execution using Router to handle quotas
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
            
        # Context Compression: Summarize solutions if too long
        all_solutions = "\n".join([f"--- Solution {i+1} ---\n{res}" for i, res in enumerate(valid_results)])
        if len(all_solutions) > 3000:
            print(f"   ✂️  Consilium context too large ({len(all_solutions)}). Compressing...")
            all_solutions = await self.orch.compressor.compress(all_solutions)
            print(f"   ✅ Compressed to {len(all_solutions)} chars.")

        # Final pass: Router (Zhipu/Gemini) acts as the "Chief Justice"
        merge_prompt = f"Tasks: {task}\n\nProposed Solutions:\n{all_solutions}\n\nPick the best or merge into one perfect implementation. Output ONLY code."
        
        return await self.orch.router.generate(merge_prompt, system_prompt="You are the Chief Justice of the AI Consilium.")

class Orchestrator:
    """
    Main Orchestrator integrated with Ralph Loop
    """
    
    def __init__(
        self,
        enable_minimal_loop: bool = True,
        tracker: Optional[TokenTracker] = None,
        enable_context_builder: bool = True,  # AntiQ v1.1
        enable_auditor: bool = True  # AntiQ v1.1
    ):
        self.planner = PlannerAgent()
        self.research = ResearchAgent()
        self.architect = ArchitectAgent()
        self.codegen = CodeGenAgent()
        self.kimi = KimiAgent()
        self.opencode = OpenCodeAgent()
        self.zhipu = ZhipuAgent()
        self.consilium = ConsiliumAgent(self)
        
        self.tracker = tracker or TokenTracker()
        self.router = MultiModelRouter()
        self.compressor = ContextCompressor(self.router)
        self.lifecycle = LifecycleManager(os.getcwd())
        self.skill_manager = SkillManager()
        self.enable_minimal_loop = enable_minimal_loop
        
        # AntiQ v1.1: Context Builder integration
        self.enable_context_builder = enable_context_builder
        self.context_builder = None
        if enable_context_builder:
            try:
                from agents.context_builder import ContextBuilder
                self.context_builder = ContextBuilder(
                    project_root=os.getcwd(),
                    router=self.router
                )
                print("   📚 Context Builder: Enabled")
            except Exception as e:
                print(f"   ⚠️  Context Builder failed to initialize: {e}")
                self.context_builder = None
        
        # AntiQ v1.1: Auditor Agent integration
        self.enable_auditor = enable_auditor
        self.auditor = None
        if enable_auditor:
            try:
                from agents.auditor import AuditorAgent
                self.auditor = AuditorAgent(
                    router=self.router,
                    audit_trail_path=".antigravity/audit_trail.jsonl"
                )
                print("   🔍 Auditor Agent: Enabled")
            except Exception as e:
                print(f"   ⚠️  Auditor failed to initialize: {e}")
                self.auditor = None
        
        self.minimal_ralph = RalphLoop(
            mode=RalphMode.MINIMAL,
            token_tracker=self.tracker
        ) if enable_minimal_loop else None


    
    async def execute(
        self,
        task: str,
        ralph_mode: Optional[str] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        
        # Phase 0: Safety Snapshot
        print("💾 Phase 0: Creating safety snapshot...")
        self.lifecycle.create_snapshot(label="swarm_execution")
        
        # AntiQ v1.1: Phase 0.5: Build Project Context (RAG)
        project_context = ""
        if self.context_builder:
            print("📚 Phase 0.5: Building project context (RAG)...")
            try:
                # Scan project if index is stale or empty
                if len(self.context_builder.index) == 0:
                    await self.context_builder.scan_project()
                
                # Retrieve relevant context for this task
                project_context = self.context_builder.build_rag_prompt(
                    task=task,
                    include_specs=True,
                    include_knowledge='b2b' in task.lower() or 'СИЗ' in task
                )
                print(f"   ✅ Retrieved context from {len(self.context_builder.retrieve_context(task))} files")
            except Exception as e:
                print(f"   ⚠️  Context Builder error: {e}. Proceeding without RAG.")
        
        # Phase 1: Planning
        print("📋 Phase 1: Planning...")
        
        # AntiQ v1.1: Phase 1.5: Spec Validation (Task-to-Plan)
        spec_path = None
        if context and context.get('require_spec', False):
            print("📑 Phase 1.5: Checking for specification...")
            task_slug = task.lower().replace(' ', '_')[:30]
            possible_specs = [
                Path(f"specs/{task_slug}.md"),
                Path(f"specs/api_{task_slug}.md"),
                Path(f"specs/feature_{task_slug}.md")
            ]
            
            # Check if spec exists
            for spec in possible_specs:
                if spec.exists():
                    spec_path = spec
                    print(f"   ✅ Found spec: {spec}")
                    break
            
            if not spec_path:
                print(f"   ⚠️  No specification found for task: {task}")
                print(f"   🚀 Consider creating a spec first using one of the templates:")
                print(f"      - specs/template_api_integration.md")
                print(f"      - specs/template_feature_implementation.md")
                print(f"      - specs/template_refactoring.md")
                
                # In strict mode, block execution
                if context.get('strict_spec', False):
                    return {
                        'success': False,
                        'error': 'No specification found and strict_spec mode is enabled',
                        'suggestion': f'Create specs/{task_slug}.md before proceeding'
                    }
        
        skills_info = self.skill_manager.get_system_prompt_extension()
        plan_prompt = f"Create a simple plan for: {task}. {skills_info}\n\n{project_context}\n\nReturn JSON with 'steps' and 'needs_research'."

        
        # Use Router for planning to avoid 429
        plan_text = await self.router.generate(plan_prompt, system_prompt="You are a senior planner. Return ONLY JSON.")
        try:
            # Basic cleaning if models return markdown
            plan_json = plan_text.replace("```json", "").replace("```", "").strip()
            plan = json.loads(plan_json)
        except:
            plan = {'steps': ['Implement'], 'needs_research': False}
        
        # Phase 2: Research
        if plan.get('needs_research'):
            print("🔍 Phase 2: Research...")
            await self.research.research(plan)
        
        # Phase 3: Architecture
        print("🏗️  Phase 3: Architecture...")
        architecture = await self.architect.design(plan)
        
        # Phase 4: Code Gen
        print("⚙️  Phase 4: Code Generation...")
        
        # Determine generation mode and platform context
        mode = context.get('mode') if context else None
        platform = context.get('platform', 'web')
        
        # Swarm Context for specialized platforms
        platform_specialization = ""
        if platform == 'godot':
            platform_specialization = "\nYou are a Godot 4.3 Expert. Use GDScript, follow signal-based patterns, and prioritize performant XR/VR logic if requested."
        elif platform == 'unreal':
            platform_specialization = "\nYou are an Unreal Engine 5.5 Expert. Use C++ or Blueprint logic, prioritize Nanite/Lumen optimization, and follow C++ coding standards."
        elif platform == 'hardware':
            platform_specialization = "\nYou are an Embedded Systems Expert. Use C++/Arduino/MicroPython, minimize memory footprint, and handle hardware interrupts safely."
        elif platform == 'blockchain':
            platform_specialization = "\nYou are a Web3/Solidity Expert. Prioritize security, gas optimization, and follow ERC standards."
        
        # Explain/Consilium/Swarm logic
        if mode == 'ui' or (mode is None and any(kw in task.lower() for kw in ['ui', 'interface', 'button', 'form', 'page', 'component'])):
            code = await self.kimi.design_ui(f"{task}{platform_specialization}", fallback_model=self.codegen)
        elif mode == 'consilium' or (mode is None and 'refactor' in task.lower()):
            code = await self.consilium.deliberate(f"{task}{platform_specialization}", context=context)
        elif mode == 'agentic' or (mode is None and any(kw in task.lower() for kw in ['agent', 'autonomous', 'scrape', 'automate'])):
            code = await self.opencode.execute_agentic_task(task, fallback_model=self.codegen)
        elif mode == 'swarm' or (mode is None and any(kw in task.lower() for kw in ['debug', 'fix', 'solve', 'complex'])):
            # Swarm Mode: Deep Reasoning via Multi-Agent Consensus
            print(f"   🌪️  Swarm Mode: Initiating deep reasoning for platform: {platform}...")
            code = await self.consilium.deliberate(f"{task}{platform_specialization}", context=context)
        else:
            # Standard generation with skill and platform context
            skill_context = ""
            for name, skill in self.skill_manager.skills.items():
                if name.lower() in task.lower():
                    skill_context = f"\nUsing Skill: {name}\n{skill.content}\n"
                    break

            code_prompt = f"Task: {task}\nPlatform: {platform}{platform_specialization}{skill_context}\nOutput ONLY code."
            # Use Router for generation
            code = await self.router.generate(code_prompt, system_prompt="You are a senior AI engineer. Output code only.")
        
        # Cleanup markdown
        code = code.replace("```python", "").replace("```gdscript", "").replace("```cpp", "").replace("```", "").strip()
        
        # AntiQ v1.1: Phase 4.5: Code Audit
        audit_result = None
        if self.auditor:
            print("🔍 Phase 4.5: Code Audit (Planner-Solver-Critic)...")
            try:
                # Determine if we need spec validation
                spec_file = None
                task_slug = task.lower().replace(' ', '_')[:30]
                possible_spec = Path(f"specs/{task_slug}.md")
                if possible_spec.exists():
                    spec_file = possible_spec.read_text()
                    print(f"   📋 Using spec: {possible_spec}")
                
                # Run audit
                audit_result = await self.auditor.audit_code(
                    code=code,
                    spec=spec_file,
                    language='python'  # TODO: auto-detect
                )
                
                # Print audit summary
                status_icon = "✅" if audit_result.passed else "❌"
                print(f"   {status_icon} Audit: {audit_result.score:.2f}/1.0 - {'PASSED' if audit_result.passed else 'FAILED'}")
                
                if audit_result.issues:
                    critical_issues = [i for i in audit_result.issues if i['severity'] == 'critical']
                    if critical_issues:
                        print(f"   ⚠️  {len(critical_issues)} CRITICAL issues found:")
                        for issue in critical_issues[:3]:  # Show top 3
                            print(f"      - Line {issue['line']}: {issue['description']}")
                
                # If audit failed critically, optionally block deployment
                if not audit_result.passed and context and context.get('strict_audit', False):
                    print("   🚫 Audit FAILED. Blocking deployment (strict mode).")
                    return {
                        'success': False,
                        'code': code,
                        'audit': audit_result,
                        'error': 'Code audit failed in strict mode'
                    }
                    
            except Exception as e:
                print(f"   ⚠️  Audit failed: {e}. Proceeding without audit.")
        
        # Phase 5: Ralph Loop
        ralph_result = None
        
        if self.enable_minimal_loop and ralph_mode is None:
            print("🔧 Auto-healing (minimal)...")
            code = await heal_code_minimal(code)
            
        elif ralph_mode in ['standard', 'deep']:
            print(f"🔄 Running Ralph Loop ({ralph_mode})...")
            mode = RalphMode.STANDARD if ralph_mode == 'standard' else RalphMode.DEEP
            ralph = RalphLoop(mode=mode, token_tracker=self.tracker)
            
            acceptance_criteria = self._build_acceptance_criteria(plan, architecture)
            
            ralph_result = await ralph.run(
                initial_code=code,
                acceptance_criteria=acceptance_criteria,
                context=context
            )
            code = ralph_result.final_code
            self._print_ralph_summary(ralph_result)
            
        return {
            'code': code,
            'ralph_result': ralph_result
        }

    def _build_acceptance_criteria(self, plan, architecture):
        return {'build_success': True, 'lint_pass': True}

    def _print_ralph_summary(self, result):
        print(f"Ralph Summary: Success={result.success}, Iters={result.total_iterations}")

def parse_ralph_flag(args) -> Optional[str]:
    """Parse --with-loop flag"""
    if '--with-loop' in args:
        idx = args.index('--with-loop')
        if idx + 1 < len(args) and not args[idx+1].startswith('-'):
            return args[idx+1]
        return 'standard'
    for arg in args:
        if arg.startswith('--with-loop='):
            return arg.split('=')[1]
    return None
