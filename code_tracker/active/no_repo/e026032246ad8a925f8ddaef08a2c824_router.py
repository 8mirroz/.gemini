�u"""
Smart Model Router - Intelligent model selection with fallback and circuit breakers.

Версия: 3.0 (MDv001 compatible)
Дата: 6 февраля 2026

Features:
- Task-based model selection
- Budget-aware routing
- Circuit breaker for provider health
- Automatic fallback on failures
- Cost tracking per request
"""

import asyncio
import os
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum

# Import model registry
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.models import (
    MODELS_REGISTRY,
    TASK_MODEL_MAPPING,
    PROVIDER_CONFIGS,
    get_model_config,
    get_models_for_task,
    estimate_cost,
)


class CircuitState(Enum):
    """Circuit breaker states."""
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Blocking requests
    HALF_OPEN = "half_open"  # Testing recovery


@dataclass
class CircuitBreaker:
    """Circuit breaker for provider health tracking."""
    failures: int = 0
    state: CircuitState = CircuitState.CLOSED
    last_failure_time: float = 0.0
    recovery_timeout: float = 60.0  # seconds
    failure_threshold: int = 3
    
    def record_failure(self):
        """Record a failure and potentially open the circuit."""
        self.failures += 1
        self.last_failure_time = time.time()
        if self.failures >= self.failure_threshold:
            self.state = CircuitState.OPEN
    
    def record_success(self):
        """Record success and reset failures."""
        self.failures = 0
        self.state = CircuitState.CLOSED
    
    def is_available(self) -> bool:
        """Check if circuit allows requests."""
        if self.state == CircuitState.CLOSED:
            return True
        if self.state == CircuitState.OPEN:
            # Check if recovery timeout passed
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = CircuitState.HALF_OPEN
                return True
            return False
        # HALF_OPEN: allow one request for testing
        return True


@dataclass
class RoutingDecision:
    """Result of model routing decision."""
    model: str
    provider: str
    tier: str
    reason: str
    estimated_cost: float
    fallbacks: List[str] = field(default_factory=list)
    features: List[str] = field(default_factory=list)


@dataclass
class RequestMetrics:
    """Metrics for a single request."""
    model: str
    provider: str
    input_tokens: int = 0
    output_tokens: int = 0
    cost: float = 0.0
    latency_ms: float = 0.0
    success: bool = True
    error: Optional[str] = None


class SmartModelRouter:
    """
    Intelligent model routing with:
    - Task-based selection
    - Budget constraints
    - Circuit breaker pattern
    - Automatic fallback
    - Cost tracking
    """
    
    def __init__(self):
        self.models = MODELS_REGISTRY
        self.circuit_breakers: Dict[str, CircuitBreaker] = {}
        self.request_history: List[RequestMetrics] = []
        self.total_cost: float = 0.0
        
        # Global proxy configuration
        self.proxy = os.getenv("GLOBAL_PROXY")
        if self.proxy:
            os.environ["HTTP_PROXY"] = self.proxy
            os.environ["HTTPS_PROXY"] = self.proxy
            # For libraries like httpx/requests:
            self.proxy_config = {
                "http://": self.proxy,
                "https://": self.proxy,
            }
        else:
            self.proxy_config = None
        
    async def select_model(
        self,
        task_type: str,
        complexity: str = "medium",
        max_cost: float = 0.01,
        require_features: Optional[List[str]] = None,
        prefer_free: bool = True,
    ) -> RoutingDecision:
        """
        Intelligent model selection based on:
        - Task type (coding, planning, design, etc.)
        - Complexity (simple, medium, complex)
        - Budget constraints
        - Required features
        - Provider health (circuit breaker)
        
        Args:
            task_type: Type of task (coding, planning, design, research, testing, security)
            complexity: simple | medium | complex
            max_cost: Maximum cost per 1K tokens (USD)
            require_features: List of required features
            prefer_free: Prefer free models when suitable
            
        Returns:
            RoutingDecision with selected model and fallbacks
        """
        
        # Step 1: Get candidates for task type
        candidates = self._filter_by_task(task_type)
        
        if not candidates:
            # Fallback to gemini-flash if no candidates
            candidates = [self._get_model_with_tier("gemini-2.0-flash")]
        
        # Step 2: Filter by complexity
        if complexity == "simple":
            candidates = [m for m in candidates if m["tier"] in ["free", "low_cost"]]
        elif complexity == "complex":
            # Allow premium for complex tasks
            pass  # Keep all tiers
        else:  # medium
            candidates = [m for m in candidates if m["tier"] in ["free", "low_cost"]]
        
        # Step 3: Filter by features
        if require_features:
            candidates = [
                m for m in candidates 
                if all(f in m.get("features", []) for f in require_features)
            ]
        
        # Step 4: Filter by budget (estimate for 1K tokens)
        candidates = [
            m for m in candidates
            if self._estimate_cost_1k(m) <= max_cost
        ]
        
        # Step 5: Filter by provider health
        candidates = [
            m for m in candidates
            if self._is_provider_healthy(m["provider"])
        ]
        
        # Step 6: Sort by preference
        if prefer_free:
            # Sort: free first, then by cost
            candidates.sort(key=lambda m: (
                0 if m["tier"] == "free" else 1,
                m["pricing"]["input"] + m["pricing"]["output"],
                -m["context"]  # Prefer larger context
            ))
        else:
            # Sort by quality (premium first)
            candidates.sort(key=lambda m: (
                0 if m["tier"] == "premium" else 1,
                -m["context"]
            ))
        
        if not candidates:
            raise ValueError(
                f"No suitable model found for task_type={task_type}, "
                f"complexity={complexity}, max_cost=${max_cost}"
            )
        
        # Select primary and fallbacks
        primary = candidates[0]
        fallbacks = [c["id"] for c in candidates[1:4]]  # Top 3 fallbacks
        
        return RoutingDecision(
            model=primary["id"],
            provider=primary["provider"],
            tier=primary["tier"],
            reason=f"Best for {task_type} (complexity: {complexity})",
            estimated_cost=self._estimate_cost_1k(primary),
            fallbacks=fallbacks,
            features=primary.get("features", [])
        )
    
    def _filter_by_task(self, task_type: str) -> List[Dict]:
        """Get models suitable for a task type."""
        suitable_model_ids = TASK_MODEL_MAPPING.get(task_type, [])
        result = []
        
        for tier, models in self.models.items():
            for model_id, config in models.items():
                if model_id in suitable_model_ids:
                    result.append({
                        "id": model_id,
                        "tier": tier,
                        **config
                    })
        
        return result
    
    def _get_model_with_tier(self, model_id: str) -> Dict:
        """Get model config with tier info."""
        for tier, models in self.models.items():
            if model_id in models:
                return {"id": model_id, "tier": tier, **models[model_id]}
        return {}
    
    def _estimate_cost_1k(self, model: Dict) -> float:
        """Estimate cost for 1K tokens (500 input + 500 output)."""
        input_cost = (500 * model["pricing"]["input"]) / 1_000_000
        output_cost = (500 * model["pricing"]["output"]) / 1_000_000
        return round(input_cost + output_cost, 6)
    
    def _is_provider_healthy(self, provider: str) -> bool:
        """Check if provider circuit breaker allows requests."""
        if provider not in self.circuit_breakers:
            self.circuit_breakers[provider] = CircuitBreaker()
        return self.circuit_breakers[provider].is_available()
    
    def record_success(self, provider: str, metrics: RequestMetrics):
        """Record successful request."""
        if provider in self.circuit_breakers:
            self.circuit_breakers[provider].record_success()
        
        self.request_history.append(metrics)
        self.total_cost += metrics.cost
    
    def record_failure(self, provider: str, error: str):
        """Record failed request and update circuit breaker."""
        if provider not in self.circuit_breakers:
            self.circuit_breakers[provider] = CircuitBreaker()
        self.circuit_breakers[provider].record_failure()
        
        self.request_history.append(RequestMetrics(
            model="unknown",
            provider=provider,
            success=False,
            error=error
        ))
    
    async def execute_with_fallback(
        self,
        decision: RoutingDecision,
        execute_fn,
        *args,
        **kwargs
    ) -> Any:
        """
        Execute request with automatic fallback on failure.
        
        Args:
            decision: RoutingDecision from select_model
            execute_fn: Async function to execute (receives model_id as first arg)
            *args, **kwargs: Additional arguments for execute_fn
            
        Returns:
            Result from execute_fn
        """
        models_to_try = [decision.model] + decision.fallbacks
        last_error = None
        
        for model_id in models_to_try:
            config = get_model_config(model_id)
            if not config:
                continue
                
            try:
                start_time = time.time()
                result = await execute_fn(model_id, *args, **kwargs)
                latency = (time.time() - start_time) * 1000
                
                # Record success metrics
                self.record_success(
                    config["provider"],
                    RequestMetrics(
                        model=model_id,
                        provider=config["provider"],
                        latency_ms=latency,
                        success=True
                    )
                )
                
                return result
                
            except Exception as e:
                last_error = str(e)
                self.record_failure(config["provider"], last_error)
                
                if model_id == models_to_try[-1]:
                    # Last fallback failed
                    raise RuntimeError(
                        f"All models failed. Last error: {last_error}"
                    )
                
                # Continue to next fallback
                continue
        
        raise RuntimeError("No models available")
    
    def get_cost_report(self) -> Dict:
        """Get cost tracking report."""
        if not self.request_history:
            return {
                "total_cost": 0.0,
                "total_requests": 0,
                "by_model": {},
                "by_provider": {},
                "success_rate": 1.0
            }
        
        by_model: Dict[str, Dict] = {}
        by_provider: Dict[str, Dict] = {}
        success_count = 0
        
        for req in self.request_history:
            # By model
            if req.model not in by_model:
                by_model[req.model] = {"cost": 0.0, "requests": 0}
            by_model[req.model]["cost"] += req.cost
            by_model[req.model]["requests"] += 1
            
            # By provider
            if req.provider not in by_provider:
                by_provider[req.provider] = {"cost": 0.0, "requests": 0}
            by_provider[req.provider]["cost"] += req.cost
            by_provider[req.provider]["requests"] += 1
            
            if req.success:
                success_count += 1
        
        return {
            "total_cost": round(self.total_cost, 4),
            "total_requests": len(self.request_history),
            "by_model": by_model,
            "by_provider": by_provider,
            "success_rate": round(success_count / len(self.request_history), 2)
        }
    
    def get_provider_status(self) -> Dict[str, str]:
        """Get status of all providers."""
        status = {}
        for provider in PROVIDER_CONFIGS.keys():
            if provider not in self.circuit_breakers:
                status[provider] = "healthy"
            else:
                cb = self.circuit_breakers[provider]
                if cb.state == CircuitState.CLOSED:
                    status[provider] = "healthy"
                elif cb.state == CircuitState.OPEN:
                    status[provider] = "unhealthy"
                else:
                    status[provider] = "recovering"
        return status


# === CONVENIENCE FUNCTIONS ===

# Global router instance
_router: Optional[SmartModelRouter] = None


def get_router() -> SmartModelRouter:
    """Get or create global router instance."""
    global _router
    if _router is None:
        _router = SmartModelRouter()
    return _router


async def quick_select(
    task_type: str,
    complexity: str = "medium"
) -> RoutingDecision:
    """Quick model selection with defaults."""
    router = get_router()
    return await router.select_model(
        task_type=task_type,
        complexity=complexity,
        max_cost=0.01,
        prefer_free=True
    )


# === EXAMPLE USAGE ===
if __name__ == "__main__":
    async def main():
        router = SmartModelRouter()
        
        # Example 1: Coding task
        decision = await router.select_model(
            task_type="coding",
            complexity="simple",
            max_cost=0.01
        )
        print(f"Coding: {decision.model} ({decision.provider}) - ${decision.estimated_cost}")
        print(f"  Fallbacks: {decision.fallbacks}")
        
        # Example 2: Complex planning
        decision = await router.select_model(
            task_type="planning",
            complexity="complex",
            max_cost=0.10
        )
        print(f"Planning: {decision.model} ({decision.provider}) - ${decision.estimated_cost}")
        
        # Example 3: Design with features
        decision = await router.select_model(
            task_type="design",
            complexity="medium",
            require_features=["multimodal"]
        )
        print(f"Design: {decision.model} ({decision.provider}) - ${decision.estimated_cost}")
        
        # Provider status
        print(f"\nProvider status: {router.get_provider_status()}")
    
    asyncio.run(main())
� *cascade08��*cascade08��u *cascade082+file:///Users/user/.gemini/agents/router.py