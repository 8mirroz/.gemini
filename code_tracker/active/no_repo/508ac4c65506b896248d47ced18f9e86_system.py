�c"""
ProductDevelopmentFlow - Multi-agent orchestration using CrewAI Flows pattern.

Версия: 3.0 (MDv001 compatible)
Дата: 6 февраля 2026

Workflow:
1. analyze_request: Plan & classify product request
2. research_phase: Tech + Design research (parallel)
3. design_phase: Generate adaptive design system
4. code_generation_phase: Multi-agent code generation
5. testing_phase: Generate & run tests
6. deployment_phase: Auto-deploy to Vercel/Railway
"""

import asyncio
import os
import sys
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Any, Optional
from enum import Enum

# Add parent to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agents.router import SmartModelRouter, RoutingDecision, get_router


class FlowPhase(Enum):
    """Phases of the product development flow."""
    ANALYZE = "analyze_request"
    RESEARCH = "research_phase"
    DESIGN = "design_phase"
    CODE = "code_generation_phase"
    TEST = "testing_phase"
    DEPLOY = "deployment_phase"


@dataclass
class FlowContext:
    """Context passed through flow phases."""
    user_input: str
    product_type: str = ""
    features: List[str] = field(default_factory=list)
    tech_stack: Dict[str, str] = field(default_factory=dict)
    research: Dict[str, Any] = field(default_factory=dict)
    design: Dict[str, Any] = field(default_factory=dict)
    code: Dict[str, Any] = field(default_factory=dict)
    tests: Dict[str, Any] = field(default_factory=dict)
    deployment: Dict[str, Any] = field(default_factory=dict)
    
    # Metrics
    start_time: Optional[datetime] = None
    phases_completed: List[str] = field(default_factory=list)
    total_cost: float = 0.0
    prompts_used: int = 0


@dataclass
class FlowResult:
    """Result of completed flow."""
    success: bool
    context: FlowContext
    build_time: str
    total_cost: float
    prompts_used: int
    deployment_url: Optional[str] = None
    error: Optional[str] = None


class ProductDevelopmentFlow:
    """
    Main orchestrator for product development.
    
    Cycles: Planning → Research → Design → Code → Test → Deploy
    
    Uses event-driven pattern (CrewAI Flows style):
    - @start() for entry point
    - @listen(event) for event handlers
    - Parallel execution where possible
    """
    
    def __init__(self):
        self.router = get_router()
        self.context: Optional[FlowContext] = None
    
    async def kickoff(self, user_input: str) -> FlowResult:
        """
        Start the product development flow.
        
        Args:
            user_input: Product description from user
            
        Returns:
            FlowResult with generated product and metrics
        """
        # Initialize context
        self.context = FlowContext(
            user_input=user_input,
            start_time=datetime.now()
        )
        
        try:
            # Phase 1: Analyze request
            await self._analyze_request()
            
            # Phase 2: Research (parallel)
            await self._research_phase()
            
            # Phase 3: Design
            await self._design_phase()
            
            # Phase 4: Code generation
            await self._code_generation_phase()
            
            # Phase 5: Testing
            await self._testing_phase()
            
            # Phase 6: Deployment
            await self._deployment_phase()
            
            # Calculate build time
            build_time = self._calculate_build_time()
            
            return FlowResult(
                success=True,
                context=self.context,
                build_time=build_time,
                total_cost=self.context.total_cost,
                prompts_used=self.context.prompts_used,
                deployment_url=self.context.deployment.get("frontend_url")
            )
            
        except Exception as e:
            return FlowResult(
                success=False,
                context=self.context,
                build_time=self._calculate_build_time(),
                total_cost=self.context.total_cost,
                prompts_used=self.context.prompts_used,
                error=str(e)
            )
    
    async def _analyze_request(self):
        """Phase 1: Analyze and plan the product."""
        decision = await self.router.select_model("planning", complexity="medium")
        self.context.prompts_used += 1
        
        # TODO: Integrate with actual LLM call
        # For now, extract basic info from user input
        user_input_lower = self.context.user_input.lower()
        
        # Detect product type
        if "landing" in user_input_lower:
            self.context.product_type = "landing_page"
        elif "ecommerce" in user_input_lower or "shop" in user_input_lower:
            self.context.product_type = "ecommerce_shop"
        elif "telegram" in user_input_lower:
            self.context.product_type = "telegram_mini_app"
        elif "saas" in user_input_lower:
            self.context.product_type = "saas_app"
        else:
            self.context.product_type = "brand_website"
        
        # Default tech stack
        self.context.tech_stack = {
            "frontend": "Next.js 15 + React 19",
            "styling": "Tailwind CSS 4",
            "backend": "Node.js + Express",
            "database": "Supabase PostgreSQL",
            "hosting": "Vercel + Railway"
        }
        
        # Detect features from input
        self.context.features = self._extract_features(self.context.user_input)
        
        self.context.phases_completed.append(FlowPhase.ANALYZE.value)
    
    async def _research_phase(self):
        """Phase 2: Research tech and design (parallel)."""
        decision = await self.router.select_model("research", complexity="medium")
        
        # Parallel research tasks
        tech_task = self._research_tech()
        design_task = self._research_design()
        
        tech_result, design_result = await asyncio.gather(tech_task, design_task)
        
        self.context.research = {
            "tech": tech_result,
            "design": design_result
        }
        self.context.prompts_used += 2
        
        self.context.phases_completed.append(FlowPhase.RESEARCH.value)
    
    async def _research_tech(self) -> Dict:
        """Research technical best practices."""
        # TODO: Integrate with search tools
        return {
            "libraries": ["react", "next.js", "tailwindcss", "framer-motion"],
            "patterns": ["app-router", "server-components", "streaming"],
            "best_practices": ["seo", "a11y", "core-web-vitals"]
        }
    
    async def _research_design(self) -> Dict:
        """Research design inspiration."""
        # TODO: Integrate with Pinterest, 21st.dev, MagicUI
        return {
            "sources": ["21st.dev", "magicui", "pinterest"],
            "components": ["hero", "features", "pricing", "cta"],
            "style": "modern-minimal"
        }
    
    async def _design_phase(self):
        """Phase 3: Generate adaptive design system."""
        decision = await self.router.select_model("design", complexity="medium")
        self.context.prompts_used += 1
        
        # TODO: Integrate with AdaptiveDesignSystem
        self.context.design = {
            "tokens": {
                "colors": {
                    "primary": "#6366f1",
                    "secondary": "#8b5cf6",
                    "accent": "#ec4899",
                    "background": "#0f0f0f",
                    "foreground": "#fafafa"
                },
                "typography": {
                    "sans": ["Inter", "system-ui", "sans-serif"],
                    "mono": ["JetBrains Mono", "monospace"]
                },
                "spacing": {"base": 4, "scale": [0, 1, 2, 4, 6, 8, 12, 16, 24, 32]}
            },
            "tailwind_config_generated": True,
            "components": ["Button", "Card", "Hero", "Features", "Pricing"]
        }
        
        self.context.phases_completed.append(FlowPhase.DESIGN.value)
    
    async def _code_generation_phase(self):
        """Phase 4: Generate code with multiple agents."""
        decision = await self.router.select_model("coding", complexity="complex")
        
        # TODO: Integrate with actual code generation
        self.context.code = {
            "frontend": {
                "files": [
                    "app/page.tsx",
                    "app/layout.tsx",
                    "components/Hero.tsx",
                    "components/Features.tsx",
                    "components/Pricing.tsx"
                ],
                "generated": True
            },
            "backend": {
                "files": [
                    "api/routes/index.ts",
                    "api/middleware/auth.ts"
                ],
                "generated": True
            },
            "config": {
                "files": [
                    "vercel.json",
                    "tailwind.config.ts",
                    "next.config.ts"
                ],
                "generated": True
            }
        }
        self.context.prompts_used += 3  # 3 agents
        
        self.context.phases_completed.append(FlowPhase.CODE.value)
    
    async def _testing_phase(self):
        """Phase 5: Generate and run tests."""
        decision = await self.router.select_model("testing", complexity="medium")
        self.context.prompts_used += 1
        
        # TODO: Integrate with actual test generation
        self.context.tests = {
            "unit": {"files": ["__tests__/components.test.tsx"], "passed": True},
            "integration": {"files": ["__tests__/api.test.ts"], "passed": True},
            "e2e": {"files": ["e2e/flow.spec.ts"], "passed": True},
            "coverage": 85
        }
        
        self.context.phases_completed.append(FlowPhase.TEST.value)
    
    async def _deployment_phase(self):
        """Phase 6: Deploy to Vercel/Railway."""
        # TODO: Integrate with actual deployment
        self.context.deployment = {
            "frontend_url": f"https://{self.context.product_type.replace('_', '-')}-demo.vercel.app",
            "backend_url": f"https://api-{self.context.product_type.replace('_', '-')}.railway.app",
            "status": "deployed",
            "timestamp": datetime.now().isoformat()
        }
        
        self.context.phases_completed.append(FlowPhase.DEPLOY.value)
    
    def _calculate_build_time(self) -> str:
        """Calculate total build time."""
        if not self.context.start_time:
            return "N/A"
        
        delta = datetime.now() - self.context.start_time
        minutes = delta.total_seconds() / 60
        
        if minutes < 1:
            return f"{delta.total_seconds():.1f}s"
        return f"{minutes:.1f}min"
    
    def _extract_features(self, text: str) -> List[str]:
        """Extract features from user input."""
        features = []
        keywords = {
            "hero": "Hero Section",
            "features": "Features Grid",
            "pricing": "Pricing Table",
            "contact": "Contact Form",
            "dark mode": "Dark Mode",
            "responsive": "Responsive Design",
            "animation": "Animations",
            "auth": "Authentication",
            "payment": "Payments",
            "newsletter": "Newsletter"
        }
        
        text_lower = text.lower()
        for keyword, feature in keywords.items():
            if keyword in text_lower:
                features.append(feature)
        
        return features if features else ["Hero Section", "Features Grid", "Responsive Design"]


# === EXAMPLE USAGE ===
if __name__ == "__main__":
    async def main():
        flow = ProductDevelopmentFlow()
        
        result = await flow.kickoff("""
            Create a modern landing page for an AI coding assistant.
            
            Features:
            - Hero section with gradient background
            - Features grid (3 columns)
            - Pricing table (3 tiers)
            - Dark mode toggle
            - Fully responsive
        """)
        
        print(f"Success: {result.success}")
        print(f"Build time: {result.build_time}")
        print(f"Cost: ${result.total_cost:.4f}")
        print(f"Prompts: {result.prompts_used}")
        print(f"URL: {result.deployment_url}")
        
        if result.context:
            print(f"\nProduct type: {result.context.product_type}")
            print(f"Features: {result.context.features}")
            print(f"Phases: {result.context.phases_completed}")
    
    asyncio.run(main())
�c*cascade082+file:///Users/user/.gemini/agents/system.py