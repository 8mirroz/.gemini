import logging
import time
from typing import Callable, Any, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("NeoSkills")

class Optimizer:
    """
    Skill for optimizing execution: token usage, cost, and latency.
    """
    def __init__(self):
        self.total_tokens = 0
        self.total_cost = 0.0
        self.model_costs = {
            "gemini-2.0-flash-thinking-exp-1219": 0.0, # Native/Free
            "gemini-2.0-flash-exp": 0.0, # Free
            "qwen-2.5-coder-32b-instruct": 0.0, # Free via OpenRouter tier
            "gpt-4o": 0.03 # Expensive per 1k input (simplified)
        }
        
    def track_usage(self, model: str, input_tokens: int, output_tokens: int):
        """
        Tracks token usage and estimates cost.
        """
        self.total_tokens += input_tokens + output_tokens
        cost_per_token = self.model_costs.get(model, 0.0) / 1000
        cost = (input_tokens + output_tokens) * cost_per_token
        self.total_cost += cost
        logger.info(f"Usage tracked: {input_tokens}/{output_tokens} tokens. Cost: ${cost:.4f}. Total: ${self.total_cost:.4f}")

    def check_parallelism(self, active_tasks: int, max_tasks: int = 5) -> bool:
        """
        Checks if new tasks can be started based on parallelism limits.
        """
        if active_tasks >= max_tasks:
            logger.warning(f"Max parallelism reached ({active_tasks}/{max_tasks}). Throttling.")
            return False
        return True

class CircuitBreaker:
    """
    Prevents cascading failures by stopping calls to a failing service.
    """
    def __init__(self, failure_threshold: int = 3, recovery_timeout: int = 60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failures = 0
        self.last_failure_time = 0
        self.state = "closed" # closed, open, half-open

    def record_failure(self):
        self.failures += 1
        self.last_failure_time = time.time()
        if self.failures >= self.failure_threshold:
            self.state = "open"
            logger.error("Circuit breaker OPEN due to failures.")

    def record_success(self):
        self.failures = 0
        self.state = "closed"

    def can_execute(self) -> bool:
        if self.state == "closed":
            return True
        if self.state == "open":
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = "half-open"
                return True
            return False
        return True # half-open

class ResultCache:
    """
    Simple in-memory cache for task results.
    """
    def __init__(self, ttl: int = 3600):
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.ttl = ttl

    def get(self, key: str) -> Optional[Any]:
        if key in self.cache:
            entry = self.cache[key]
            if time.time() - entry["timestamp"] < self.ttl:
                logger.info(f"Cache hit for key: {key[:50]}...")
                return entry["result"]
            else:
                del self.cache[key]
        return None

    def set(self, key: str, result: Any):
        self.cache[key] = {
            "result": result,
            "timestamp": time.time()
        }

def retry_with_backoff(func: Callable, retries: int = 3, backoff_factor: float = 1.5) -> Any:
    """
    Decorator or helper to retry a function with exponential backoff.
    """
    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            wait = backoff_factor ** attempt
            logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying in {wait:.1f}s...")
            time.sleep(wait)
    raise Exception(f"Function failed after {retries} retries.")
