import logging
import random
from typing import Dict, Optional, Any
from .config import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("NeoRouter")

class Router:
    """
    Intelligent Model Router for the Neo Algorithm.
    Prioritizes free models for coding/research and native models for high-level planning.
    """
    def __init__(self, config: Any):
        self.config = config
        self.routes = {
            "planning": ["gemini-2.0-flash-thinking-exp-1219", "gpt-4o", "gpt-5.3-codez"],
            "coding": ["qwen-2.5-coder-32b-instruct", "sonar-pro", "deepseek-coder-v2", "gpt-5.3-codez"],
            "research": ["sonar-pro", "perplexity-pplx-7b-online"],
            "general": ["gemini-2.0-flash-exp", "llama-3-70b-instruct"],
            "codez": ["gpt-5.3-codez"]
        }
        self.model_status_cache = {} # To track availability/latency
        self.safe_mode = False
        self.fast_mode = False

    def enable_safe_mode(self):
        self.safe_mode = True
        logger.info("Router: Safe Mode ENABLED.")

    def prioritize_fast_models(self):
        self.fast_mode = True
        logger.info("Router: Fast Model Prioritization ENABLED.")

    def get_model(self, task_type: str, complexity: str = "medium") -> str:
        """
        Selects the best model for the given task.
        """
        if self.safe_mode:
            return self.config.get_model("fallback")
            
        if self.fast_mode and task_type != "planning":
            return self.config.get_model("fast")

        primary_model = self.config.get_model(task_type)
        
        # Check if primary is available (simulation)
        if self._is_available(primary_model):
            logger.info(f"Selected primary model: {primary_model} for task: {task_type}")
            return primary_model
            
        # Fallback logic
        fallback = self.config.get_model("fallback")
        logger.warning(f"Primary model {primary_model} unavailable. Using fallback: {fallback}")
        return fallback

    def _is_available(self, model_name: str) -> bool:
        """
        Mock availability check.
        In a real scenario, this would check API health or quota limits.
        """
        # Simulate occasional unavailability
        # return random.random() > 0.05 
        return True

    def optimize_cost(self, candidates: list) -> str:
        """
        Selects the cheapest model from candidates.
        """
        # Placeholder for cost logic
        return candidates[0]

if __name__ == "__main__":
    from .config import config
    router = Router(config)
    print(f"Routing planning task: {router.get_model('planning')}")
    print(f"Routing coding task: {router.get_model('coding')}")
