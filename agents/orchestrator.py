"""
Orchestrator with Ralph Loop Integration - Refactored
"""

import asyncio
import os
from typing import Dict, Any, Optional, List
from pathlib import Path
import json
import httpx

# System Utils
from utils.router import MultiModelRouter
from utils.compressor import ContextCompressor
from utils.ralph_loop import RalphLoop, RalphMode, heal_code_minimal
from utils.token_tracker import TokenTracker
from skills.manager import SkillManager
from utils.lifecycle import LifecycleManager
from design.pinterest_scanner import PinterestScanner

# Agents Package
from agents.base import BaseAgent
from agents.standard import PlannerAgent, ResearchAgent, ArchitectAgent, CodeGenAgent
from agents.specialized import KimiAgent, OpenCodeAgent, ZhipuAgent
from agents.consilium import ConsiliumAgent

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
        self.pinterest_scanner = PinterestScanner()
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
        """Unified execution flow using Service Pattern"""
        
        # 0. Preparation & Context
        project_context = await self._phase_prepare_context(task)
        
        # 1. Planning
        plan = await self._phase_plan(task, project_context, context)
        if isinstance(plan, dict) and not plan.get('success', True):
            return plan # Spec validation failure
            
        # 2. Research & Architecture
        if plan.get('needs_research'):
            print("🔍 Phase 2: Research...")
            await self.research.research(plan)
            
        print("🏗️ Phase 3: Architecture...")
        architecture = await self.architect.design(plan)
        
        # 3. Generation
        code = await self._phase_generate(task, plan, architecture, context)
        
        # 4. Audit
        audit_result = await self._phase_audit(task, code, context)
        if audit_result and not audit_result.passed and context and context.get('strict_audit'):
            return {'success': False, 'code': code, 'audit': audit_result, 'error': 'Audit failed'}

        # 5. Healing (Ralph Loop)
        final_code, ralph_result = await self._phase_heal(code, plan, architecture, ralph_mode, context)
        
        return {
            'success': True,
            'code': final_code,
            'ralph_result': ralph_result,
            'audit': audit_result
        }

    async def _phase_prepare_context(self, task: str) -> str:
        """Phase 0: Building project context (RAG)"""
        print("💾 Phase 0: Creating safety snapshot...")
        self.lifecycle.create_snapshot(label="swarm_execution")
        
        if not self.context_builder:
            return ""
            
        print("📚 Phase 0.5: Building project context (RAG)...")
        try:
            if len(self.context_builder.index) == 0:
                await self.context_builder.scan_project()
            
            # Retrieve relevant context for this task
            project_context = self.context_builder.build_rag_prompt(
                task=task,
                include_specs=True,
                include_knowledge='b2b' in task.lower() or 'СИЗ' in task
            )
            print(f"   ✅ Retrieved context from {len(self.context_builder.retrieve_context(task))} files")
            return project_context
        except Exception as e:
            print(f"   ⚠️  Context Builder error: {e}. Proceeding without RAG.")
            return ""

    async def _phase_plan(self, task: str, project_context: str, context: Optional[Dict]) -> Dict:
        """Phase 1: Planning & Spec Validation"""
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
        
        # Determine planning providers based on eco mode
        eco_level = os.getenv('ANTIGRAVITY_ECO_MODE', 'eco1')
        priority = None
        
        # Smart Classification: Skip paid models if task is trivial
        is_trivial = len(task) < 50 and any(k in task.lower() for k in ['fix', 'typo', 'rename', 'delete', 'clean'])
        
        if eco_level == 'eco1' and os.getenv('ANTIGRAVITY_MODE') == 'economy' and not is_trivial:
            # Eco1: Force Paid models for complex planning
            priority = ['gemini', 'openai']
        
        plan_text = await self.router.generate(plan_prompt, system_prompt="You are a senior planner. Return ONLY JSON.", priority_providers=priority)
        try:
            # Basic cleaning if models return markdown
            plan_json = plan_text.replace("```json", "").replace("```", "").strip()
            return json.loads(plan_json)
        except:
            return {'steps': ['Implement'], 'needs_research': False}

    async def _phase_generate(self, task: str, plan: Dict, architecture: Dict, context: Optional[Dict]) -> str:
        """Phase 4: Code Generation using Swarm/Specialized Agents"""
        print("⚙️  Phase 4: Code Generation...")
        
        # Determine generation mode and platform context
        mode = context.get('mode') if context else None
        platform = context.get('platform', 'web') if context else 'web'
        
        # Swarm Context for specialized platforms
        platform_specialization = self._get_platform_specialization(platform)
        
        eco_level = os.getenv('ANTIGRAVITY_ECO_MODE', 'eco1')
        
        # Explain/Consilium/Swarm logic
        if eco_level == 'eco3' and os.getenv('ANTIGRAVITY_MODE') == 'economy':
            # In ECO3, we bypass specialized remote agents and use Local via Router
            print("   🏠 ECO3: Using Local Model for generation...")
            code = await self.router.generate(f"Task: {task}\nPlatform: {platform}", system_prompt="You are a senior AI engineer. Output code only.")
        elif mode == 'ui' or (mode is None and any(kw in task.lower() for kw in ['ui', 'interface', 'button', 'form', 'page', 'component'])):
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

            # Enrichment: Pinterest Visual DNA for Design tasks
            visual_context = ""
            if any(kw in task.lower() for kw in ['ui', 'design', 'style', 'interface']):
                profile_url = context.get('pinterest_profile', 'https://ru.pinterest.com/deushareAI/')
                print(f"   🧠 Enriching task with Pinterest Visual Intelligence...")
                dna = await self.pinterest_scanner.extract_visual_dna(profile_url)
                visual_context = self.pinterest_scanner.format_as_prompt_context(dna)

            code_prompt = f"Task: {task}\nPlatform: {platform}{platform_specialization}{skill_context}{visual_context}\nOutput ONLY code."
            # Use Router for generation
            code = await self.router.generate(code_prompt, system_prompt="You are a senior AI engineer. Output code only.")
        
        # Cleanup markdown
        return self._cleanup_markdown(code)

    async def _phase_audit(self, task: str, code: str, context: Optional[Dict]) -> Any:
        """Phase 4.5: Code Audit"""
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
                # This logic is moved to the execute method for early exit
                    
            except Exception as e:
                print(f"   ⚠️  Audit failed: {e}. Proceeding without audit.")
        return audit_result

    async def _phase_heal(self, code: str, plan: Dict, arch: Dict, ralph_mode: str, context: Optional[Dict]) -> tuple:
        """Phase 5: Self-Healing Loop"""
        ralph_result = None
        
        if self.enable_minimal_loop and ralph_mode is None:
            print("🔧 Auto-healing (minimal)...")
            code = await heal_code_minimal(code)
            
        elif ralph_mode in ['standard', 'deep']:
            print(f"🔄 Running Ralph Loop ({ralph_mode})...")
            mode = RalphMode.STANDARD if ralph_mode == 'standard' else RalphMode.DEEP
            ralph = RalphLoop(mode=mode, token_tracker=self.tracker)
            
            acceptance_criteria = self._build_acceptance_criteria(plan, arch)
            
            ralph_result = await ralph.run(
                initial_code=code,
                acceptance_criteria=acceptance_criteria,
                context=context
            )
            code = ralph_result.final_code
            self._print_ralph_summary(ralph_result)
        return code, ralph_result

    def _get_platform_specialization(self, platform: str) -> str:
        specs = {
            'godot': "\nYou are a Godot 4.3 Expert. Use GDScript, follow signal-based patterns, and prioritize performant XR/VR logic if requested.",
            'unreal': "\nYou are an Unreal Engine 5.5 Expert. Use C++ or Blueprint logic, prioritize Nanite/Lumen optimization, and follow C++ coding standards.",
            'hardware': "\nYou are an Embedded Systems Expert. Use C++/Arduino/MicroPython, minimize memory footprint, and handle hardware interrupts safely.",
            'blockchain': "\nYou are a Web3/Solidity Expert. Prioritize security, gas optimization, and follow ERC standards.",
        }
        return specs.get(platform, "")

    def _cleanup_markdown(self, code: str) -> str:
        for lang in ['python', 'gdscript', 'cpp', 'javascript', 'typescript', 'json']:
            code = code.replace(f"```{lang}", "")
        return code.replace("```", "").strip()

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
