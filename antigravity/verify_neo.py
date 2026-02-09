import logging
import sys
from pathlib import Path

# Add the parent directory to sys.path to run as a script
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from neo.conductor import Conductor
from neo.config import config
from neo.router import Router
from neo.agents.validator import Validator
from neo.agents.ralph_loop import RalphLoop

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("NeoVerification")

def verify_neo():
    logger.info("Starting Neo Verification...")

    # 1. Config Test
    logger.info(f"Loaded Planning Model: {config.get_model('planning')}")
    assert config.get_model('planning') is not None, "Config failed to load planning model"

    # 2. Router Test
    router = Router(config)
    planning_model = router.get_model("planning")
    coding_model = router.get_model("coding")
    logger.info(f"Router selected: Planning={planning_model}, Coding={coding_model}")
    assert planning_model != coding_model, "Router should distinguish between task types"

    # 3. Validator Test
    validator = Validator(config)
    bad_code = "password = '123'"
    validation_result = validator.validate_code(bad_code)
    logger.info(f"Validation result for bad code: {validation_result}")
    assert not validation_result['valid'], "Validator failed to catch hardcoded secret"

    # 4. Conductor Workflow Simulation
    logger.info("Initializing Conductor...")
    conductor = Conductor()
    
    goal = "Create a simple Python script to calculate Fibonacci sequence and validate it."
    logger.info(f"Ingesting goal: {goal}")
    conductor.ingest_goal(goal)
    
    initial_task_count = len(conductor.plan)
    logger.info(f"Conductor decomposed goal into {initial_task_count} tasks.")
    assert initial_task_count > 0, "Conductor failed to decompose goal"

    logger.info("Running Conductor loop...")
    conductor.run()

    # Verify all tasks completed
    # Verify all tasks completed
    completed_tasks = [t for t in conductor.plan if t.status == "completed"]
    logger.info(f"Completed {len(completed_tasks)}/{len(conductor.plan)} tasks.")
    assert len(completed_tasks) == len(conductor.plan), "Not all tasks completed successfully"

    # 4.1. Test Failure & Circuit Breaker
    logger.info("Testing Failure & Circuit Breaker...")
    from neo.conductor import Task
    fail_task = Task("Task designed to fail", "coding")
    conductor._execute_task(fail_task) # Should trigger retry logic and fail
    assert fail_task.status == "failed", "Task should have failed"
    assert conductor.circuit_breaker.failures > 0, "Circuit breaker should record failure"
    
    # 4.2. Test Optimizer Tracking
    logger.info("Testing Optimizer...")
    assert conductor.optimizer.total_tokens > 0, "Optimizer should have tracked tokens from successful tasks"
    logger.info(f"Total simulated cost: ${conductor.optimizer.total_cost:.4f}")

    # 5. Ralph Loop Test (Retrospective)
    ralph = RalphLoop()
    # Log some dummy data
    from neo.conductor import Task
    dummy_task = Task("Dummy Task", "coding")
    ralph.log_execution(dummy_task, duration=70.0, cost=0.0, success=True) # > 60s should trigger recommendation
    recommendations = ralph.analyze_performance()
    logger.info(f"Ralph Loop Recommendations: {recommendations}")
    assert len(recommendations) > 0, "Ralph Loop failed to generate recommendations"

    logger.info("Neo Verification Completed Successfully! 🚀")

if __name__ == "__main__":
    verify_neo()
