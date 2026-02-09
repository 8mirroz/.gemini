"""
Utils Package - Antigravity Toolkit
"""

# Lazy imports to avoid dependency issues
def __getattr__(name):
    if name == 'SemanticCache':
        from utils.cache import SemanticCache
        return SemanticCache
    elif name == 'RouterCircuitBreaker':
        from utils.cache import RouterCircuitBreaker
        return RouterCircuitBreaker
    elif name == 'MultiModelRouter':
        from utils.router import MultiModelRouter
        return MultiModelRouter
    elif name == 'HooksManager':
        from utils.hooks import HooksManager
        return HooksManager
    raise AttributeError(f"module 'utils' has no attribute '{name}'")

__all__ = [
    'SemanticCache',
    'RouterCircuitBreaker', 
    'MultiModelRouter',
    'HooksManager',
]
