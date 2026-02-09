"""
Hooks System for Antigravity Agents
Based on community AfterAgent pattern from Gemini CLI Ralph extension.

Enables:
- Pre/Post execution hooks
- Custom context injection
- Security policy enforcement
- Workflow automation
"""

import asyncio
from typing import Callable, Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime


class HookType(Enum):
    """Types of hooks in the agent lifecycle"""
    BEFORE_PLAN = "before_plan"
    AFTER_PLAN = "after_plan"
    BEFORE_CODE = "before_code"
    AFTER_CODE = "after_code"
    BEFORE_VALIDATE = "before_validate"
    AFTER_VALIDATE = "after_validate"
    AFTER_AGENT = "after_agent"  # Ralph Loop pattern
    ON_ERROR = "on_error"


@dataclass
class HookContext:
    """Context passed to hooks"""
    task: str
    phase: str
    code: Optional[str] = None
    validation_result: Optional[Dict] = None
    error: Optional[Exception] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class HookResult:
    """Result returned from a hook"""
    success: bool
    modified_code: Optional[str] = None
    modified_context: Optional[Dict] = None
    abort: bool = False
    message: Optional[str] = None


# Type alias for hook functions
HookFunction = Callable[[HookContext], HookResult]


class HooksManager:
    """
    Manages lifecycle hooks for agent execution.
    Inspired by Gemini CLI AfterAgent pattern.
    """
    
    def __init__(self):
        self._hooks: Dict[HookType, List[HookFunction]] = {
            hook_type: [] for hook_type in HookType
        }
        self._async_hooks: Dict[HookType, List[Callable]] = {
            hook_type: [] for hook_type in HookType
        }
        self.execution_log: List[Dict] = []
    
    def register(self, hook_type: HookType, func: HookFunction) -> None:
        """Register a synchronous hook"""
        self._hooks[hook_type].append(func)
    
    def register_async(self, hook_type: HookType, func: Callable) -> None:
        """Register an async hook"""
        self._async_hooks[hook_type].append(func)
    
    def unregister(self, hook_type: HookType, func: HookFunction) -> None:
        """Unregister a hook"""
        if func in self._hooks[hook_type]:
            self._hooks[hook_type].remove(func)
        if func in self._async_hooks[hook_type]:
            self._async_hooks[hook_type].remove(func)
    
    async def trigger(self, hook_type: HookType, context: HookContext) -> HookResult:
        """
        Trigger all hooks of a given type.
        Returns combined result - any abort=True will abort the chain.
        """
        final_result = HookResult(success=True)
        
        # Run sync hooks
        for hook in self._hooks[hook_type]:
            try:
                result = hook(context)
                self._log_execution(hook_type, hook.__name__, result)
                
                if result.abort:
                    return result
                
                # Apply modifications
                if result.modified_code:
                    context.code = result.modified_code
                    final_result.modified_code = result.modified_code
                
            except Exception as e:
                self._log_execution(hook_type, hook.__name__, HookResult(success=False, message=str(e)))
                if hook_type != HookType.ON_ERROR:
                    await self.trigger(HookType.ON_ERROR, HookContext(
                        task=context.task,
                        phase=f"hook_{hook_type.value}",
                        error=e
                    ))
        
        # Run async hooks
        for hook in self._async_hooks[hook_type]:
            try:
                result = await hook(context)
                self._log_execution(hook_type, hook.__name__, result)
                
                if result.abort:
                    return result
                
                if result.modified_code:
                    context.code = result.modified_code
                    final_result.modified_code = result.modified_code
                    
            except Exception as e:
                self._log_execution(hook_type, hook.__name__, HookResult(success=False, message=str(e)))
        
        return final_result
    
    def _log_execution(self, hook_type: HookType, hook_name: str, result: HookResult) -> None:
        """Log hook execution for debugging"""
        self.execution_log.append({
            "timestamp": datetime.now().isoformat(),
            "hook_type": hook_type.value,
            "hook_name": hook_name,
            "success": result.success,
            "abort": result.abort,
            "message": result.message
        })
    
    def get_execution_log(self) -> List[Dict]:
        """Get the execution log"""
        return self.execution_log.copy()
    
    def clear_log(self) -> None:
        """Clear execution log"""
        self.execution_log.clear()


# ============================================
# Pre-built Hooks (Community Patterns)
# ============================================

def security_policy_hook(context: HookContext) -> HookResult:
    """
    Security policy enforcement hook.
    Blocks execution if code contains dangerous patterns.
    """
    if not context.code:
        return HookResult(success=True)
    
    dangerous_patterns = [
        "os.system(",
        "subprocess.call(",
        "eval(",
        "exec(",
        "__import__(",
        "open('/etc",
        "rm -rf",
        "sudo",
    ]
    
    for pattern in dangerous_patterns:
        if pattern in context.code:
            return HookResult(
                success=False,
                abort=True,
                message=f"🚫 Security policy violation: detected '{pattern}' in code"
            )
    
    return HookResult(success=True)


def logging_hook(context: HookContext) -> HookResult:
    """Simple logging hook for debugging"""
    print(f"   🪝 Hook: {context.phase} for task '{context.task[:50]}...'")
    return HookResult(success=True)


async def after_agent_loop_hook(context: HookContext) -> HookResult:
    """
    AfterAgent hook pattern from Ralph extension.
    Enables iterative improvement loops.
    """
    # Check if improvement is needed based on validation
    if context.validation_result and not context.validation_result.get('passed', True):
        print("   🔄 AfterAgent: Triggering improvement loop...")
        return HookResult(
            success=True,
            message="Improvement loop triggered",
            metadata={"should_iterate": True}
        )
    
    return HookResult(success=True)


# Global hooks manager instance
hooks = HooksManager()

# Register default hooks
hooks.register(HookType.BEFORE_CODE, security_policy_hook)
hooks.register(HookType.AFTER_CODE, logging_hook)
hooks.register_async(HookType.AFTER_AGENT, after_agent_loop_hook)
