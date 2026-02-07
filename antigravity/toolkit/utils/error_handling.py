"""
Error Handling Utilities for Ralph Loop
"""

import logging
import asyncio
import time
from typing import Callable, Any, TypeVar, List

T = TypeVar("T")

class BaseError(Exception):
    """Base error class for Ralph Loop"""
    pass

class RecoverableError(BaseError):
    """Errors that can be fixed by retrying or adjusting the prompt"""
    pass

class UserInputError(BaseError):
    """Errors requiring user intervention"""
    pass

class FatalError(BaseError):
    """Critical errors that stop execution"""
    pass

class CircuitBreaker:
    """
    Prevents infinite loops and repeated failures.
    """
    def __init__(self, failure_threshold: int = 3, recovery_timeout: int = 60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.last_failure_time = 0
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN

    def can_execute(self) -> bool:
        if self.state == "OPEN":
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = "HALF_OPEN"
                return True
            return False
        return True

    def record_failure(self):
        self.failure_count += 1
        self.last_failure_time = time.time()
        if self.failure_count >= self.failure_threshold:
            self.state = "OPEN"
            logging.error(f"CircuitBreaker OPENED after {self.failure_count} failures")

    def record_success(self):
        self.failure_count = 0
        self.state = "CLOSED"

def api_call_with_retry(max_retries: int = 3, backoff_factor: float = 1.5):
    """Decorator for API calls with exponential backoff"""
    def decorator(func: Callable[..., Any]):
        async def wrapper(*args, **kwargs):
            retries = 0
            while retries < max_retries:
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    retries += 1
                    wait_time = backoff_factor ** retries
                    logging.warning(f"API call failed: {e}. Retrying in {wait_time:.1f}s ({retries}/{max_retries})")
                    if retries >= max_retries:
                        raise FatalError(f"API call failed after {max_retries} retries: {e}")
                    await asyncio.sleep(wait_time)
        return wrapper
    return decorator
