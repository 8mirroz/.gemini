import logging
import sys
from pathlib import Path

# Add the parent directory to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from neo.conductor import Conductor, Task
from neo.config import config

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("NeoPerplexityTest")

def test_perplexity_coding():
    logger.info("Starting Perplexity Coding Test...")
    conductor = Conductor()
    
    # Manually set the model for coding to sonar-pro for this test
    # (Router would normally do this if qwen is down)
    config.model_settings["coding_model"] = "sonar-pro"
    
    task = Task("Write a Python function to calculate the square root of a number using Newton's method", "coding")
    conductor.plan = [task]
    conductor.tasks[task.id] = task
    
    logger.info("Executing coding task via Perplexity...")
    conductor.run()
    
    logger.info(f"Task status: {task.status}")
    logger.info(f"Result (Code):\n{task.result}")
    
    assert task.status == "completed", "Task should be completed"
    assert "def " in task.result or "import " in task.result or "print" in task.result, "Result should contain code"
    
    logger.info("Perplexity Coding Test Successful! 🚀")

if __name__ == "__main__":
    test_perplexity_coding()
