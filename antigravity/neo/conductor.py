from typing import List, Dict, Any, Optional
import uuid
import logging
import time
from .config import config
from .skills.common_skills import Optimizer, CircuitBreaker, ResultCache, retry_with_backoff
from .integrations.perplexity import PerplexityClient
from .integrations.codez import CodezClient
from .router import Router
from .agents.ralph_loop import RalphLoop
from .agents.validator import Validator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("NeoConductor")

class Task:
    def __init__(self, description: str, task_type: str = "general", dependencies: List[str] = None):
        self.id = str(uuid.uuid4())
        self.description = description
        self.task_type = task_type
        self.dependencies = dependencies or []
        self.status = "pending" # pending, in_progress, completed, failed
        self.result = None
        self.assigned_agent = None

class Conductor:
    """
    Central orchestrator for the Neo Algorithm.
    Manages task lifecycle: Ingestion -> Decomposition -> Delegation -> Execution -> Verification.
    """
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.plan: List[Task] = []
        self.context: Dict[str, Any] = {}
        self.optimizer = Optimizer()
        self.circuit_breaker = CircuitBreaker()
        self.cache = ResultCache()
        self.router = Router(config)
        self.ralph = RalphLoop()
        self.validator = Validator(config)
        self.perplexity = PerplexityClient() # Use local client
        self.codez = CodezClient()
        self.start_time = 0

    def ingest_goal(self, goal: str) -> None:
        """
        Takes a high-level goal and initiates the planning phase.
        """
        logger.info(f"Ingesting goal: {goal}")
        self.context["goal"] = goal
        self.context["status"] = "planning"
        
        # In a real implementation, this would call load_plan or use a Planner Agent
        # For now, we simulate a simple decomposition
        self._decompose_goal(goal)

    def _decompose_goal(self, goal: str) -> None:
        """
        Decomposes the main goal into initial high-level tasks.
        Uses the 'planning_model' from config.
        """
        logger.info("Decomposing goal into tasks...")
        # TODO: call LLM (self.config.get_model("planning")) to generate tasks
        
        # Simulation
        task1 = Task("Research existing solutions", "research")
        task2 = Task("Design architecture", "planning", dependencies=[task1.id])
        task3 = Task("Implement prototype", "coding", dependencies=[task2.id])
        
        self.tasks[task1.id] = task1
        self.tasks[task2.id] = task2
        self.tasks[task3.id] = task3
        self.plan = [task1, task2, task3]
        
        logger.info(f"Created {len(self.plan)} tasks.")

    def run(self):
        """
        Main execution loop.
        Iterates through tasks, checks dependencies, and delegates to agents.
        """
        logger.info("Starting Neo execution loop...")
        
        while any(t.status != "completed" for t in self.plan):
            for task in self.plan:
                if task.status == "pending" and self._check_dependencies(task):
                    self._execute_task(task)
            
            # Simple break for simulation to avoid infinite loop if tasks fail
            if all(t.status in ["completed", "failed"] for t in self.plan):
                break

    def _check_dependencies(self, task: Task) -> bool:
        """
        Returns True if all dependencies for the task are completed.
        """
        for dep_id in task.dependencies:
            if self.tasks[dep_id].status != "completed":
                return False
        return True

    def _execute_task(self, task: Task) -> None:
        """
        Delegates the task to the appropriate agent/model based on task type.
        Includes error handling (Circuit Breaker) and Optimization tracking.
        """
        if not self.circuit_breaker.can_execute():
            logger.warning("Circuit Breaker is OPEN. Skipping task execution.")
            task.status = "failed"
            return

        logger.info(f"Executing task: {task.description} ({task.task_type})")
        task.status = "in_progress"
        self.start_time = time.time()
        
        model = self.router.get_model(task.task_type)
        logger.info(f"Routing to model: {model}")
        
        # Check Cache
        cache_key = f"{task.task_type}:{task.description}"
        cached_result = self.cache.get(cache_key)
        if cached_result:
            task.result = cached_result
            task.status = "completed"
            return

        def task_action():
            # Simulation logic
            # Inject failure for testing purposes if 'fail' is in description
            if "fail" in task.description.lower():
                raise Exception("Simulated Failure")
            
            # Real integration for Perplexity
            if model == "sonar-pro":
                if task.task_type == "coding":
                    res = self.perplexity.code_gen(task.description)
                    return res.get("extracted_code", "Error in code gen")
                else:
                    res = self.perplexity.search(task.description)
                    return res['choices'][0]['message']['content']

            # Codez Integration
            if model == "gpt-5.3-codez":
                res = self.codez.generate(task.description)
                if "error" in res:
                    raise Exception(f"Codez Error: {res['error']}")
                return res["content"]

            return f"Result of {task.description} using {model}"

        try:
            # Use retry logic
            result = retry_with_backoff(task_action, retries=3)
            
            task.result = result
            task.status = "completed"
            
            # Save to Cache
            self.cache.set(cache_key, result)
            
            duration = time.time() - self.start_time
            
            # Track usage (simulated tokens)
            self.optimizer.track_usage(model, 100, 200) 
            self.circuit_breaker.record_success()
            self.ralph.log_execution(task, duration, 0.0, True)
            self.ralph.apply_auto_optimizations(self.router)
            
            logger.info(f"Task {task.id} completed in {duration:.2f}s.")
            
        except Exception as e:
            logger.error(f"Task {task.id} failed after retries: {e}")
            task.status = "failed"
            self.circuit_breaker.record_failure()
            self.ralph.log_execution(task, time.time() - self.start_time, 0.0, False)
            self.ralph.apply_auto_optimizations(self.router)

if __name__ == "__main__":
    conductor = Conductor()
    conductor.ingest_goal("Create a Neo algorithm prototype")
    conductor.run()
