"""
Ralph Wiggum Loop - Self-Healing Code Engine
"""

import asyncio
import logging
import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime

import json
from utils.router import MultiModelRouter

from utils.error_handling import (
    CircuitBreaker,
    api_call_with_retry
)
from utils.token_tracker import TokenTracker
from utils.quality_gates import QualityGates, ValidationResult
from utils.ralph_config import RalphMode, RalphConfig, RALPH_CONFIGS, MODEL_DEGRADATION

@dataclass
class RalphIteration:
    """Data for a single iteration"""
    iteration: int
    model: str
    validation: ValidationResult
    code_before: str
    code_after: str
    cost: float
    duration_ms: int
    timestamp: datetime

@dataclass
class RalphResult:
    """Final result of Ralph Loop"""
    success: bool
    final_code: str
    iterations: List[RalphIteration]
    total_iterations: int
    total_cost: float
    total_duration_ms: int
    exit_reason: str
    metadata: Dict[str, Any] = field(default_factory=dict)

class RalphLoop:
    """
    Ralph Wiggum Loop Engine
    """
    
    def __init__(
        self,
        mode: RalphMode = RalphMode.STANDARD,
        config: Optional[RalphConfig] = None,
        token_tracker: Optional[TokenTracker] = None,
        quality_gates: Optional[QualityGates] = None
    ):
        self.mode = mode
        self.config = config or RALPH_CONFIGS[mode]
        self.tracker = token_tracker or TokenTracker()
        self.router = MultiModelRouter()
        self.gates = quality_gates or QualityGates()
        self.circuit_breaker = CircuitBreaker(
            failure_threshold=3,
            recovery_timeout=60
        )
        
        self.iterations_history: List[RalphIteration] = []
        self.best_result: Optional[tuple[str, ValidationResult]] = None
        self.interrupted = False
        
        self.logger = logging.getLogger(f"ralph.{mode.value}")
    
    async def run(
        self,
        initial_code: str,
        acceptance_criteria: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> RalphResult:
        """
        Main Ralph Loop
        """
        start_time = datetime.now()
        self.logger.info(f"Starting Ralph Loop ({self.mode.value})")
        
        current_code = initial_code
        iteration = 1
        exit_reason = "unknown"
        
        try:
            while await self._should_continue(iteration):
                iter_start = datetime.now()
                
                # === STEP 1: VALIDATE ===
                validation = await self._validate_code(current_code, acceptance_criteria, context)
                
                # === STEP 2: CHECK COMPLETION ===
                if validation.complete:
                    exit_reason = "complete"
                    self.logger.info(f"✓ Success after {iteration} iterations")
                    break
                
                # === STEP 3: TRACK BEST RESULT ===
                if self._is_better_than_best(validation):
                    self.best_result = (current_code, validation)
                
                # === STEP 4: CIRCUIT BREAKER ===
                if not self.circuit_breaker.can_execute():
                    exit_reason = "circuit_breaker"
                    self.logger.error("Circuit breaker opened - stopping loop")
                    break
                
                # === STEP 5: SELECT MODEL ===
                model = self._select_model(iteration)
                
                # === STEP 6: GENERATE FIX ===
                fixed_code = await self._generate_fix(
                    current_code=current_code,
                    validation=validation,
                    model=model,
                    context=context
                )
                
                # === STEP 7: RECORD ITERATION ===
                iter_duration = (datetime.now() - iter_start).total_seconds() * 1000
                iter_cost = self.tracker.calculate_cost(
                    model=model,
                    input_tokens=len(current_code) // 4,
                    output_tokens=len(fixed_code) // 4
                )
                
                self.iterations_history.append(RalphIteration(
                    iteration=iteration,
                    model=model,
                    validation=validation,
                    code_before=current_code,
                    code_after=fixed_code,
                    cost=iter_cost,
                    duration_ms=int(iter_duration),
                    timestamp=datetime.now()
                ))
                
                self.tracker.total_cost += iter_cost
                
                # === STEP 8: PROGRESS ===
                if self.config.show_progress:
                    self._show_progress(iteration, validation, iter_cost)
                
                # === STEP 9: UPDATE STATE ===
                current_code = fixed_code
                iteration += 1
                
                # === STEP 10: CIRCUIT BREAKER UPDATE ===
                if len(validation.issues) > 0:
                    self.circuit_breaker.record_failure()
        
        except KeyboardInterrupt:
            exit_reason = "user_interrupt"
            self.interrupted = True
            self.logger.info("Loop interrupted by user")
            if self.best_result:
                current_code = self.best_result[0]
        
        except Exception as e:
            exit_reason = "error"
            self.logger.error(f"Fatal error in Ralph Loop: {e}")
            # Don't crash, just return failed result
            # raise e
        
        # === CHECK EXIT REASONS ===
        if exit_reason == "unknown":
            if iteration > self.config.max_iterations:
                exit_reason = "max_iterations"
            elif self.tracker.total_cost >= self.config.cost_limit_usd:
                exit_reason = "cost_limit"
        
        total_duration = (datetime.now() - start_time).total_seconds() * 1000
        
        return RalphResult(
            success=(exit_reason == "complete"),
            final_code=current_code,
            iterations=self.iterations_history,
            total_iterations=iteration - 1,
            total_cost=round(self.tracker.total_cost, 4),
            total_duration_ms=int(total_duration),
            exit_reason=exit_reason,
            metadata={
                'mode': self.mode.value,
                'best_iteration': self._find_best_iteration(),
                'circuit_breaker_triggers': self.circuit_breaker.failure_count
            }
        )

    # ... Private methods (simplified for implementation speed) ...
    async def _should_continue(self, iteration: int) -> bool:
        if iteration > self.config.max_iterations: return False
        if self.tracker.total_cost >= self.config.cost_limit_usd: return False
        if self.interrupted: return False
        return True

    async def _validate_code(self, code: str, acceptance_criteria: Dict[str, Any], context: Optional[Dict[str, Any]]) -> ValidationResult:
        return await self.gates.validate(code, self.config.quality_gates, acceptance_criteria, context)

    def _select_model(self, iteration: int) -> str:
        if not self.config.adaptive_degradation:
            return self.config.initial_model
        return MODEL_DEGRADATION.get(iteration, MODEL_DEGRADATION[max(MODEL_DEGRADATION.keys())])

    @api_call_with_retry(max_retries=3)
    async def _generate_fix(self, current_code: str, validation: ValidationResult, model: str, context: Optional[Dict[str, Any]]) -> str:
        # Prompt construction
        issues_str = "\n".join([f"- [{i['gate']}] {i['message']}" for i in validation.issues])
        context_str = f"\n\nContext:\n{context}" if context else ""
        
        prompt = f"""You are a senior engineer fixing code based on validation errors.
        
        CURRENT CODE:
        ```
        {current_code}
        ```
        
        ISSUES:
        {issues_str}
        
        REQUIREMENTS:
        - Fix ONLY the listed issues.
        - Preserve logic and style.
        - Do not add comments like // fixed.
        {context_str}
        
        FIXED CODE:
        ```
        """
        
        try:
            fixed_code = await self.router.generate(prompt, system_prompt="You are a senior engineer fixing code. Output ONLY code.")
            return self._extract_code_from_response(fixed_code)
        except Exception as e:
            self.logger.error(f"LLM generation failed: {e}")
            return current_code

    def _extract_code_from_response(self, response: str) -> str:
        import re
        matches = re.findall(r'```(?:\w+)?\n(.*?)```', response, re.DOTALL)
        return matches[0].strip() if matches else response.strip()

    def _is_better_than_best(self, validation: ValidationResult) -> bool:
        if not self.best_result: return True
        current_passed = sum(validation.gates_passed.values())
        best_passed = sum(self.best_result[1].gates_passed.values())
        return current_passed > best_passed

    def _find_best_iteration(self) -> Optional[int]:
        if not self.iterations_history: return None
        best = max(self.iterations_history, key=lambda x: sum(x.validation.gates_passed.values()))
        return best.iteration

    def _show_progress(self, iteration: int, validation: ValidationResult, cost: float):
        passed = sum(validation.gates_passed.values())
        total = len(validation.gates_passed)
        print(f"Ralph ({self.mode.value}) Iter {iteration}: {passed}/{total} gates passed. Cost: ${self.tracker.total_cost:.4f}")

# Convenience functions
async def heal_code_minimal(code: str) -> str:
    ralph = RalphLoop(mode=RalphMode.MINIMAL)
    result = await ralph.run(code, acceptance_criteria={'build_success': True})
    return result.final_code
