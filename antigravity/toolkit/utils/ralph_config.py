"""
Configuration for Ralph Loop
"""

from typing import List, Dict, Any
from dataclasses import dataclass
from enum import Enum

class RalphMode(Enum):
    """Modes for Ralph Loop"""
    MINIMAL = "minimal"      # Tier 1: always on in background
    STANDARD = "standard"    # Tier 2: --with-loop flag
    DEEP = "deep"           # Tier 3: /deep-review command

@dataclass
class RalphConfig:
    """Config for a single Ralph Loop mode"""
    mode: RalphMode
    scope: List[str]
    max_iterations: int
    cost_limit_usd: float
    initial_model: str
    quality_gates: List[str]
    show_progress: bool = True
    allow_interrupt: bool = True
    adaptive_degradation: bool = True

# Predefined configurations
RALPH_CONFIGS = {
    RalphMode.MINIMAL: RalphConfig(
        mode=RalphMode.MINIMAL,
        scope=['syntax', 'imports', 'type_errors'],
        max_iterations=3,
        cost_limit_usd=0.05,
        initial_model='gemini-2.0-flash',
        quality_gates=['build_success'],
        show_progress=False,  # Silent
        allow_interrupt=False,
        adaptive_degradation=False  # Always Flash
    ),
    
    RalphMode.STANDARD: RalphConfig(
        mode=RalphMode.STANDARD,
        scope=['code_gen', 'refactor', 'bug_fix', 'tests'],
        max_iterations=6,
        cost_limit_usd=0.20,
        initial_model='gemini-2.0-pro',
        quality_gates=['build_success', 'lint_pass', 'type_check', 'tests_pass'],
        show_progress=True,
        allow_interrupt=True,
        adaptive_degradation=True
    ),
    
    RalphMode.DEEP: RalphConfig(
        mode=RalphMode.DEEP,
        scope=['all', 'architecture', 'security', 'performance', 'tests'],
        max_iterations=12,
        cost_limit_usd=0.60,
        initial_model='gemini-2.0-pro',
        quality_gates=['build_success', 'lint_pass', 'type_check', 'tests_pass', 'architecture_check'],
        show_progress=True,
        allow_interrupt=True,
        adaptive_degradation=True
    )
}

# Model degradation schedule
MODEL_DEGRADATION = {
    1: 'gemini-2.0-pro',
    2: 'gemini-2.0-pro',
    3: 'gemini-2.0-flash',
    4: 'gemini-2.0-flash',
    5: 'gemini-2.0-flash-lite',
    6: 'gemini-2.0-flash-lite',
}
