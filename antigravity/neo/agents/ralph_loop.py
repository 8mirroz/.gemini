from typing import List, Dict, Any, TYPE_CHECKING
import logging

if TYPE_CHECKING:
    from ..conductor import Task

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("RalphLoop")

class RalphLoop:
    """
    Self-Improvement Agent for the Neo Algorithm.
    Analyzes execution metrics, identifies inefficiencies, and proposes optimizations.
    """
    def __init__(self):
        self.metrics_log: List[Dict[str, Any]] = []

    def log_execution(self, task: Task, duration: float, cost: float, success: bool):
        """
        Logs metrics for a completed task.
        """
        entry = {
            "task_id": task.id,
            "task_type": task.task_type,
            "duration": duration,
            "cost": cost,
            "success": success
        }
        self.metrics_log.append(entry)
        
        # Trigger analysis if enough data collected in this run
        if len(self.metrics_log) % 5 == 0:
            self.analyze_performance()

    def analyze_performance(self) -> List[str]:
        """
        Analyzes logged metrics to find patterns.
        """
        logger.info("Analyzing performance data...")
        recommendations = []
        
        # Example analysis logic
        failed_tasks = [m for m in self.metrics_log if not m["success"]]
        if failed_tasks:
            recommendations.append(f"High failure rate detected ({len(failed_tasks)} failures). Review error handling.")
            
        slow_tasks = [m for m in self.metrics_log if m["duration"] > 60.0] # e.g. > 1 min
        if slow_tasks:
            recommendations.append(f"Performance bottleneck: {len(slow_tasks)} tasks took > 60s. Consider parallelization.")

        if recommendations:
            logger.info("Recommendations generated:")
            for rec in recommendations:
                logger.info(f"- {rec}")
                
        return recommendations

    def apply_auto_optimizations(self, router: Any):
        """
        Automatically adjusts router settings based on performance data.
        """
        logger.info("Applying auto-optimizations...")
        failed_tasks = [m for m in self.metrics_log[-10:] if not m["success"]]
        
        if len(failed_tasks) > 2:
            logger.warning("High failure rate in recent tasks. Switching to fallback models.")
            router.enable_safe_mode()
        
        slow_tasks = [m for m in self.metrics_log[-10:] if m["duration"] > 30.0]
        if len(slow_tasks) > 3:
            logger.warning("Performance issues detected. Prioritizing fast models.")
            router.prioritize_fast_models()
