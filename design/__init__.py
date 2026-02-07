"""
Design module for Antigravity system.
"""

from .adaptive_system import (
    AdaptiveDesignSystem,
    DesignTokens,
    DesignOutput,
    ComponentSpec,
    get_design_system,
)

__all__ = [
    "AdaptiveDesignSystem",
    "DesignTokens",
    "DesignOutput",
    "ComponentSpec",
    "get_design_system",
]
