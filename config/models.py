"""
Model Registry - 20+ AI моделей с ценами, лимитами и use cases.

Версия: 3.0 (MDv001 compatible)
Дата: 6 февраля 2026
"""

from typing import Dict, List, Any, Optional

# === MODEL REGISTRY ===
MODELS_REGISTRY: Dict[str, Dict[str, Any]] = {
    # === TIER 1: FREE MODELS (Primary - 80% of requests) ===
    "free": {
        "gemini-2.0-flash": {
            "provider": "google",
            "pricing": {"input": 0.075, "output": 0.30},  # per 1M tokens
            "context": 1_000_000,
            "rpm": 15,  # requests per minute (free tier)
            "features": ["fast", "multimodal", "vision"],
            "use_cases": ["quick_tasks", "iteration", "testing", "design"]
        },
        "qwen3-coder-480b": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},  # FREE via OpenRouter
            "context": 32_768,
            "rpm": 50,  # 50/day free
            "features": ["coding", "reasoning"],
            "use_cases": ["code_generation", "debugging", "refactoring"]
        },
        "gemini-2.0-flash-lite": {
            "provider": "google",
            "pricing": {"input": 0.0, "output": 0.0},  # FREE
            "context": 128_000,
            "rpm": 30,
            "features": ["fast", "efficient"],
            "use_cases": ["quick_edits", "simple_logic", "summarization"]
        },
        "xiaomi-mimo-v2-flash": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},  # FREE
            "context": 256_000,
            "rpm": 50,
            "features": ["reasoning", "long_context"],
            "use_cases": ["complex_analysis", "research", "large_codebases"]
        },
        "devstral-2-2512": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},  # FREE
            "context": 64_000,
            "rpm": 50,
            "features": ["coding", "open_source"],
            "use_cases": ["enterprise_coding", "swe_bench", "testing"]
        }
    },
    
    # === TIER 2: LOW-COST MODELS (Fallback) ===
    "low_cost": {
        "gemini-2.0-pro": {
            "provider": "google",
            "pricing": {"input": 0.35, "output": 1.05},
            "context": 2_000_000,
            "rpm": 360,  # Pro tier
            "features": ["reasoning", "long_context"],
            "use_cases": ["complex_tasks", "architecture", "planning"]
        },
        "gpt-4o-mini": {
            "provider": "openai",
            "pricing": {"input": 0.15, "output": 0.60},
            "context": 128_000,
            "rpm": 500,
            "features": ["smart", "balanced"],
            "use_cases": ["production_code", "tool_use", "reasoning"]
        },
        "minimax-m2.1": {
            "provider": "openrouter",
            "pricing": {"input": 0.28, "output": 1.20},
            "context": 128_000,
            "rpm": 100,
            "features": ["multilingual", "coding"],
            "use_cases": ["i18n", "global_apps", "translations"]
        },
        "sonar-pro": {
            "provider": "perplexity",
            "pricing": {"input": 1.00, "output": 1.00},
            "context": 127_000,
            "rpm": 50,
            "features": ["search", "citations", "real_time"],
            "use_cases": ["research", "fact_checking", "market_analysis"]
        }
    },
    
    # === TIER 3: PREMIUM MODELS (Critical tasks only) ===
    "premium": {
        "claude-opus-4": {
            "provider": "anthropic",
            "pricing": {"input": 15.00, "output": 75.00},
            "context": 200_000,
            "rpm": 50,
            "features": ["reasoning", "quality", "safety"],
            "use_cases": ["critical_architecture", "security_review", "complex_decisions"]
        },
        "gpt-5.2": {
            "provider": "openai",
            "pricing": {"input": 1.75, "output": 14.00},
            "context": 400_000,
            "rpm": 10_000,
            "features": ["reasoning", "multimodal"],
            "use_cases": ["complex_reasoning", "production", "multimodal_tasks"]
        }
    },
    
    # === TIER 4: LOCAL MODELS (Privacy/Offline) ===
    "local": {
        "llama-3.1-8b": {
            "provider": "ollama",
            "pricing": {"input": 0, "output": 0},  # FREE (local)
            "context": 128_000,
            "rpm": 999,  # local = no limit
            "features": ["privacy", "offline"],
            "use_cases": ["sensitive_data", "offline_dev", "air_gapped"]
        },
        "qwen2.5-coder-7b": {
            "provider": "ollama",
            "model_id": "qwen2.5-coder:7b",
            "pricing": {"input": 0, "output": 0},
            "context": 32_768,
            "rpm": 999,
            "features": ["coding", "fast", "local"],
            "use_cases": ["code_generation", "refactoring", "local_development"]
        },
        "qwen3-7b": {
            "provider": "ollama",
            "model_id": "qwen3:latest",
            "pricing": {"input": 0, "output": 0},
            "context": 32_768,
            "rpm": 999,
            "features": ["reasoning", "general", "local"],
            "use_cases": ["reasoning", "critique", "planning"]
        },
        "qwen2.5-14b": {
            "provider": "ollama",
            "pricing": {"input": 0, "output": 0},
            "context": 32_768,
            "rpm": 999,
            "features": ["multilingual", "fast"],
            "use_cases": ["local_testing", "privacy", "experiments"]
        }
    }
}

# === TASK-TO-MODEL MAPPING ===
TASK_MODEL_MAPPING: Dict[str, List[str]] = {
    "planning": ["gemini-2.0-pro", "gpt-5.2", "claude-opus-4"],
    "coding": ["qwen3-coder-480b", "gpt-4o-mini", "devstral-2-2512"],
    "design": ["gemini-2.0-flash", "gpt-5.2"],
    "research": ["sonar-pro", "xiaomi-mimo-v2-flash", "gemini-2.0-pro"],
    "testing": ["gemini-2.0-flash", "qwen2.5-14b", "devstral-2-2512"],
    "security": ["claude-opus-4", "gemini-2.0-pro"],
    "documentation": ["gemini-2.0-flash", "sonar-pro"],
    "quick_edit": ["gemini-2.0-flash", "qwen3-coder-480b"],
}

# === PROVIDER CONFIGS ===
PROVIDER_CONFIGS: Dict[str, Dict[str, Any]] = {
    "google": {
        "base_url": None,  # Uses google-generativeai SDK
        "env_key": "GEMINI_API_KEY",
        "supports_streaming": True,
        "supports_function_calling": True,
    },
    "openrouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "env_key": "OPENROUTER_API_KEY",
        "supports_streaming": True,
        "supports_function_calling": True,
    },
    "anthropic": {
        "base_url": None,  # Uses anthropic SDK
        "env_key": "ANTHROPIC_API_KEY",
        "supports_streaming": True,
        "supports_function_calling": True,
    },
    "openai": {
        "base_url": None,  # Uses openai SDK
        "env_key": "OPENAI_API_KEY",
        "supports_streaming": True,
        "supports_function_calling": True,
    },
    "perplexity": {
        "base_url": "https://api.perplexity.ai",
        "env_key": "PERPLEXITY_API_KEY",
        "supports_streaming": True,
        "supports_function_calling": False,
    },
    "ollama": {
        "base_url": "http://localhost:11434",
        "env_key": None,  # Local, no key needed
        "supports_streaming": True,
        "supports_function_calling": False,
    },
}


def get_model_config(model_id: str) -> Optional[Dict[str, Any]]:
    """Get configuration for a specific model."""
    for tier, models in MODELS_REGISTRY.items():
        if model_id in models:
            return {"id": model_id, "tier": tier, **models[model_id]}
    return None


def get_models_for_task(task_type: str) -> List[str]:
    """Get ordered list of models suitable for a task type."""
    return TASK_MODEL_MAPPING.get(task_type, ["gemini-2.0-flash"])


def get_free_models() -> List[str]:
    """Get list of all free model IDs."""
    return list(MODELS_REGISTRY.get("free", {}).keys())


def estimate_cost(model_id: str, input_tokens: int, output_tokens: int) -> float:
    """Estimate cost for a request in USD."""
    config = get_model_config(model_id)
    if not config:
        return 0.0
    
    input_cost = (input_tokens * config["pricing"]["input"]) / 1_000_000
    output_cost = (output_tokens * config["pricing"]["output"]) / 1_000_000
    return round(input_cost + output_cost, 6)
