Ö;"""
Model Registry - 20+ AI Ğ¼Ğ¾Ğ´ĞµĞ»ĞµĞ¹ Ñ Ñ†ĞµĞ½Ğ°Ğ¼Ğ¸, Ğ»Ğ¸Ğ¼Ğ¸Ñ‚Ğ°Ğ¼Ğ¸ Ğ¸ use cases.

Ğ’ĞµÑ€ÑĞ¸Ñ: 3.0 (MDv001 compatible)
Ğ”Ğ°Ñ‚Ğ°: 6 Ñ„ĞµĞ²Ñ€Ğ°Ğ»Ñ 2026
"""

from typing import Dict, List, Any, Optional

# === MODEL REGISTRY ===
MODELS_REGISTRY: Dict[str, Dict[str, Any]] = {
    # === TIER 1: FREE MODELS (Primary - 80% of requests) ===
    "free": {
        "gemini-1.5-flash": {
            "provider": "google",
            "pricing": {"input": 0.0, "output": 0.0},
            "context": 1_000_000,
            "rpm": 15,
            "features": ["fast", "multimodal"],
            "use_cases": ["quick_tasks", "iteration"]
        },
        "qwen/qwen3-coder:free": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},
            "context": 128_000,
            "rpm": 50,
            "features": ["coding", "sota"],
            "use_cases": ["code_generation", "code_review"]
        },
        "google/gemma-3-12b-it:free": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},
            "context": 32_000,
            "rpm": 30,
            "features": ["efficient", "instruct"],
            "use_cases": ["chat", "logic"]
        },
        "meta-llama/llama-3.3-70b-instruct:free": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},
            "context": 128_000,
            "rpm": 20,
            "features": ["reasoning", "powerful"],
            "use_cases": ["complex_analysis", "planning"]
        },
        "mistralai/mistral-small-3.1-24b-instruct:free": {
            "provider": "openrouter",
            "pricing": {"input": 0, "output": 0},
            "context": 32_000,
            "rpm": 50,
            "features": ["coding", "fast"],
            "use_cases": ["testing", "refactoring"]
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
    "planning": ["meta-llama/llama-3.3-70b-instruct:free", "gemini-1.5-flash", "gpt-4o"],
    "coding": ["qwen/qwen3-coder:free", "gemini-1.5-flash", "mistralai/mistral-small-3.1-24b-instruct:free"],
    "design": ["gemini-1.5-flash", "qwen/qwen3-coder:free"],
    "research": ["meta-llama/llama-3.3-70b-instruct:free", "gemini-1.5-flash"],
    "testing": ["mistralai/mistral-small-3.1-24b-instruct:free", "gemini-1.5-flash"],
    "security": ["claude-opus-3", "meta-llama/llama-3.3-70b-instruct:free"],
    "documentation": ["google/gemma-3-12b-it:free", "gemini-1.5-flash"],
    "quick_edit": ["gemini-1.5-flash", "mistralai/mistral-small-3.1-24b-instruct:free"],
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
É *cascade08ÉÓ*cascade08Óù *cascade08ù‚ *cascade08‚‚*cascade08‚ö *cascade08öû*cascade08ûü *cascade08üÿ*cascade08ÿ” *cascade08”–*cascade08–² *cascade08²¶*cascade08¶º *cascade08ºÂ*cascade08ÂÃ *cascade08ÃÅ *cascade08Åã *cascade08ãè*cascade08èé *cascade08éê *cascade08êî*cascade08îò *cascade08òù*cascade08ùú *cascade08úü *cascade08ü‡‡ˆ *cascade08ˆ*cascade08’ *cascade08’¿¿À *cascade08ÀÌ*cascade08ÌÍ *cascade08Íããç *cascade08çô*cascade08ô÷ *cascade08÷Î*cascade08ÎĞ *cascade08ĞØ*cascade08ØÙ *cascade08ÙÚ*cascade08ÚÛ *cascade08Û‘ *cascade08‘’ *cascade08’¡*cascade08¡· *cascade08·¸*cascade08¸¿*cascade08¿À *cascade08ÀÁ *cascade08ÁÃ*cascade08ÃÄ *cascade08ÄÅ*cascade08ÅÆ *cascade08ÆÉ*cascade08ÉÊ *cascade08ÊÌ*cascade08ÌÑ *cascade08Ñï *cascade08ïğ *cascade08ğô*cascade08ôõ *cascade08õ÷*cascade08÷ø *cascade08øù*cascade08ù *cascade08ª *cascade08ªÅ *cascade08ÅÆ*cascade08ÆÇ *cascade08Çà *cascade08àá*cascade08áı *cascade08ış *cascade08ş€	*cascade08€		 *cascade08	†	*cascade08†	Š	 *cascade08Š	‹	 *cascade08‹		 *cascade08	“	*cascade08“	²	 *cascade08²	´	*cascade08´	µ	 *cascade08µ	¶	*cascade08¶	º	 *cascade08º	»	 *cascade08»	½	*cascade08½	¾	 *cascade08¾	¿	*cascade08¿	Ö	 *cascade08Ö	×	 *cascade08×	Ø	*cascade08Ø	Ú	 *cascade08Ú	Ü	*cascade08Ü	İ	 *cascade08İ	Ş	 *cascade08Ş	ß	 *cascade08ß	à	 *cascade08à	á	*cascade08á	â	 *cascade08â	ê	*cascade08ê	ì	 *cascade08ì	í	*cascade08í	ï	 *cascade08ï	ñ	 *cascade08ñ	÷	*cascade08÷	ü	 *cascade08ü	ğ
 *cascade08ğ
ñ
*cascade08ñ
ò
 *cascade08ò
ó
*cascade08ó
Œ *cascade08Œ*cascade08ª *cascade08ª®*cascade08®¯ *cascade08¯°*cascade08°· *cascade08·¸*cascade08
¸¹ ¹º*cascade08
º» »½*cascade08
½¾ ¾¿*cascade08¿Ş *cascade08Şá*cascade08áâ *cascade08âã*cascade08ãä *cascade08äå*cascade08åæ *cascade08æç*cascade08çè *cascade08èë*cascade08
ëì ìî*cascade08îò *cascade08ò÷*cascade08÷ù *cascade08ù‘ *cascade08‘’*cascade08’”*cascade08”• *cascade08•–*cascade08–™ *cascade08™›*cascade08›œ *cascade08œ *cascade08 ¡ *cascade08¡¢ *cascade08¢¤*cascade08¤¦ *cascade08¦¨*cascade08¨ª *cascade08ª¬*cascade08¬­ *cascade08­¯*cascade08¯° *cascade08°± *cascade08±µ*cascade08µ¶ *cascade08¶¹*cascade08¹¾ *cascade08¾² *cascade08²³*cascade08³´ *cascade08´¸*cascade08¸ë *cascade08ëõ*cascade08õö*cascade08öø *cascade08øù*cascade08ù˜ *cascade08˜™ *cascade08™š*cascade08š› *cascade08›Ÿ*cascade08Ÿ£ *cascade08£¤*cascade08¤¥ *cascade08¥¦*cascade08¦§ *cascade08§ª*cascade08ª« *cascade08«®*cascade08®Ø *cascade08ØÙ*cascade08ÙÚ *cascade08ÚÛ*cascade08ÛÜ *cascade08Üã*cascade08ã… *cascade08…‡*cascade08‡­ *cascade08­®*cascade08®½ *cascade08½¿*cascade08¿Ù *cascade08ÙÜ*cascade08Üõ *cascade08õö*cascade08ö” *cascade08”™*cascade08™ *cascade08¢*cascade08¢¤ *cascade08¤¥*cascade08¥Ù *cascade08Ùå*cascade08åæ *cascade08æé*cascade08éë *cascade08ëì*cascade08ì¨ *cascade08¨ç*cascade08çù$ *cascade08ù$ú$*cascade08ú$û$ *cascade08û$%*cascade08%‚% *cascade08‚%‰%*cascade08‰%Š% *cascade08Š%‹%*cascade08‹%Œ% *cascade08Œ%‘%*cascade08‘%’% *cascade08’%›%*cascade08›%œ% *cascade08œ%Ÿ%*cascade08Ÿ%£% *cascade08£%¤% *cascade08¤%¥% *cascade08¥%ª% *cascade08ª%«%*cascade08«%¬% *cascade08¬%­%*cascade08­%±% *cascade08±%²% *cascade08²%³% *cascade08³%·% *cascade08·%º%*cascade08º%»% *cascade08»%¼%*cascade08¼%Ñ% *cascade08Ñ%Ó%*cascade08Ó%Ô% *cascade08Ô%Õ%*cascade08Õ%Ú%*cascade08Ú%Ü% *cascade08Ü%İ% *cascade08İ%ß%*cascade08ß%à% *cascade08à%á% *cascade08á%æ%*cascade08æ%ê% *cascade08ê%ë%*cascade08ë%ì%*cascade08ì%ğ% *cascade08ğ%ñ% *cascade08ñ%ú% *cascade08ú%ş% *cascade08ş%Š&*cascade08Š&& *cascade08&œ&*cascade08œ&& *cascade08&& *cascade08&«& *cascade08«&Æ& *cascade08Æ&Ï& *cascade08Ï&Ó& *cascade08Ó&İ&*cascade08İ&Ş& *cascade08Ş&ß&*cascade08ß&à& *cascade08à&è&*cascade08è&ş& *cascade08ş&„'*cascade08„'…' *cascade08…'ˆ'*cascade08ˆ'‰' *cascade08‰'Œ'*cascade08Œ'' *cascade08''*cascade08'' *cascade08''*cascade08'‘' *cascade08‘'”'*cascade08”'•' *cascade08•'–'*cascade08–'—' *cascade08—'™'*cascade08™'š' *cascade08š'Ÿ'*cascade08Ÿ'¤' *cascade08¤'¯' *cascade08¯'¸' *cascade08¸'Í' *cascade08Í'Ù'*cascade08Ù'ß' *cascade08ß'ë'*cascade08ë'ì' *cascade08ì'í' *cascade08í'ú' *cascade08ú'û' *cascade08û'(*cascade08(°( *cascade08°(±(*cascade08±(µ( *cascade08µ(¶(*cascade08¶(·( *cascade08·(½(*cascade08½(¾( *cascade08¾(Å(*cascade08Å(Æ( *cascade08Æ(Ç(*cascade08Ç(È( *cascade08È(Í(*cascade08Í(Î( *cascade08Î(Ø(*cascade08Ø(Ù( *cascade08Ù(Û(*cascade08Û(÷( *cascade08÷(û(*cascade08û(ü( *cascade08ü(€)*cascade08€)) *cascade08)„)*cascade08„)…) *cascade08…)†) *cascade08†)ˆ)*cascade08ˆ)‰) *cascade08‰)Œ)*cascade08Œ)) *cascade08))*cascade08)”) *cascade08”)•) *cascade08•)–) *cascade08–)›) *cascade08›)œ)*cascade08œ)) *cascade08))*cascade08)¢) *cascade08¢)£)*cascade08£)¤)*cascade08¤)Ã) *cascade08Ã)Ì) *cascade08Ì)Ğ) *cascade08Ğ)Ö)*cascade08Ö)×) *cascade08×)Ù)*cascade08Ù)Ü) *cascade08Ü)á)*cascade08á)â) *cascade08â)î)*cascade08î)ï) *cascade08ï)ñ) *cascade08ñ)ó)*cascade08ó)ô) *cascade08ô)õ) *cascade08õ)ø)*cascade08ø)ı) *cascade08ı)Ê0 *cascade08Ê02*cascade082Š4 *cascade08Š4“4*cascade08“4¡4 *cascade08¡4¢4*cascade08¢4Ö; *cascade082+file:///Users/user/.gemini/config/models.py