"""
Cost Dashboard - Real-time cost tracking and optimization.

Версия: 3.0 (MDv001 compatible)
Дата: 6 февраля 2026

Features:
- Per-request cost recording
- Per-product cost aggregation
- Model usage statistics
- Cost optimization recommendations
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from collections import defaultdict
import json


@dataclass
class CostEntry:
    """Single cost entry."""
    timestamp: datetime
    model: str
    provider: str
    input_tokens: int
    output_tokens: int
    cost: float
    task_type: str
    product_id: Optional[str] = None


@dataclass
class ProductCost:
    """Aggregated cost for a product."""
    product_id: str
    product_type: str
    total_cost: float
    total_requests: int
    start_time: datetime
    end_time: Optional[datetime] = None
    entries: List[CostEntry] = field(default_factory=list)


@dataclass
class CostReport:
    """Cost tracking report."""
    total_cost: float
    total_requests: int
    by_model: Dict[str, Dict[str, Any]]
    by_provider: Dict[str, Dict[str, Any]]
    by_task_type: Dict[str, Dict[str, Any]]
    by_product: Dict[str, Dict[str, Any]]
    free_tier_percentage: float
    recommendations: List[str]
    period_start: datetime
    period_end: datetime


class CostDashboard:
    """
    Real-time cost tracking and optimization.
    
    Tracks:
    - Individual request costs
    - Product-level costs
    - Model/provider usage
    - Optimization recommendations
    """
    
    def __init__(self):
        self.entries: List[CostEntry] = []
        self.products: Dict[str, ProductCost] = {}
        self._current_product_id: Optional[str] = None
    
    def start_product(self, product_id: str, product_type: str):
        """Start tracking a new product."""
        self._current_product_id = product_id
        self.products[product_id] = ProductCost(
            product_id=product_id,
            product_type=product_type,
            total_cost=0.0,
            total_requests=0,
            start_time=datetime.now()
        )
    
    def end_product(self, product_id: str):
        """Mark product as complete."""
        if product_id in self.products:
            self.products[product_id].end_time = datetime.now()
        self._current_product_id = None
    
    def record(
        self,
        model: str,
        provider: str,
        input_tokens: int,
        output_tokens: int,
        cost: float,
        task_type: str = "unknown"
    ):
        """Record a cost entry."""
        entry = CostEntry(
            timestamp=datetime.now(),
            model=model,
            provider=provider,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cost=cost,
            task_type=task_type,
            product_id=self._current_product_id
        )
        
        self.entries.append(entry)
        
        # Update product if tracking
        if self._current_product_id and self._current_product_id in self.products:
            product = self.products[self._current_product_id]
            product.total_cost += cost
            product.total_requests += 1
            product.entries.append(entry)
    
    def generate_report(
        self,
        period_hours: int = 24
    ) -> CostReport:
        """Generate cost tracking report."""
        period_end = datetime.now()
        period_start = period_end - timedelta(hours=period_hours)
        
        # Filter entries by period
        period_entries = [
            e for e in self.entries
            if e.timestamp >= period_start
        ]
        
        if not period_entries:
            return CostReport(
                total_cost=0.0,
                total_requests=0,
                by_model={},
                by_provider={},
                by_task_type={},
                by_product={},
                free_tier_percentage=100.0,
                recommendations=["No data to analyze"],
                period_start=period_start,
                period_end=period_end
            )
        
        # Aggregate by model
        by_model: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {"cost": 0.0, "requests": 0, "tokens": 0}
        )
        for e in period_entries:
            by_model[e.model]["cost"] += e.cost
            by_model[e.model]["requests"] += 1
            by_model[e.model]["tokens"] += e.input_tokens + e.output_tokens
        
        # Aggregate by provider
        by_provider: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {"cost": 0.0, "requests": 0}
        )
        for e in period_entries:
            by_provider[e.provider]["cost"] += e.cost
            by_provider[e.provider]["requests"] += 1
        
        # Aggregate by task type
        by_task_type: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {"cost": 0.0, "requests": 0}
        )
        for e in period_entries:
            by_task_type[e.task_type]["cost"] += e.cost
            by_task_type[e.task_type]["requests"] += 1
        
        # Aggregate by product
        by_product: Dict[str, Dict[str, Any]] = {}
        for pid, product in self.products.items():
            if product.start_time >= period_start:
                by_product[pid] = {
                    "type": product.product_type,
                    "cost": product.total_cost,
                    "requests": product.total_requests,
                    "duration": self._format_duration(
                        product.start_time,
                        product.end_time or datetime.now()
                    )
                }
        
        # Calculate totals
        total_cost = sum(e.cost for e in period_entries)
        total_requests = len(period_entries)
        
        # Calculate free tier percentage
        free_requests = sum(
            1 for e in period_entries
            if e.cost == 0
        )
        free_tier_percentage = (
            (free_requests / total_requests * 100) if total_requests > 0 else 0
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            by_model, by_provider, by_task_type, free_tier_percentage
        )
        
        return CostReport(
            total_cost=round(total_cost, 4),
            total_requests=total_requests,
            by_model=dict(by_model),
            by_provider=dict(by_provider),
            by_task_type=dict(by_task_type),
            by_product=by_product,
            free_tier_percentage=round(free_tier_percentage, 1),
            recommendations=recommendations,
            period_start=period_start,
            period_end=period_end
        )
    
    def _format_duration(self, start: datetime, end: datetime) -> str:
        """Format duration between two times."""
        delta = end - start
        minutes = delta.total_seconds() / 60
        if minutes < 1:
            return f"{delta.total_seconds():.1f}s"
        return f"{minutes:.1f}min"
    
    def _generate_recommendations(
        self,
        by_model: Dict,
        by_provider: Dict,
        by_task_type: Dict,
        free_tier_pct: float
    ) -> List[str]:
        """Generate cost optimization recommendations."""
        recommendations = []
        
        # Check free tier usage
        if free_tier_pct >= 80:
            recommendations.append(
                f"✅ Excellent! {free_tier_pct:.0f}% requests on free tier (target: 80%)"
            )
        elif free_tier_pct >= 60:
            recommendations.append(
                f"⚠️ {free_tier_pct:.0f}% on free tier. Consider using Qwen3-Coder for more coding tasks"
            )
        else:
            recommendations.append(
                f"❌ Only {free_tier_pct:.0f}% on free tier. Review model selection for simple tasks"
            )
        
        # Check for expensive models
        for model, stats in by_model.items():
            if stats["cost"] > 0.50:
                recommendations.append(
                    f"💰 {model} cost ${stats['cost']:.2f}. Consider cheaper alternatives for non-critical tasks"
                )
        
        # Check task optimization
        for task, stats in by_task_type.items():
            if task == "coding" and stats["cost"] > 0:
                recommendations.append(
                    f"💡 Use Qwen3-Coder-480b (FREE) for coding tasks instead of paid models"
                )
        
        if not recommendations:
            recommendations.append("✅ All models optimal for current workload")
        
        return recommendations
    
    def get_product_summary(self, product_id: str) -> Optional[Dict]:
        """Get summary for a specific product."""
        if product_id not in self.products:
            return None
        
        product = self.products[product_id]
        return {
            "product_id": product_id,
            "product_type": product.product_type,
            "total_cost": round(product.total_cost, 4),
            "total_requests": product.total_requests,
            "duration": self._format_duration(
                product.start_time,
                product.end_time or datetime.now()
            ),
            "cost_by_model": self._aggregate_product_by_model(product)
        }
    
    def _aggregate_product_by_model(self, product: ProductCost) -> Dict[str, float]:
        """Aggregate product costs by model."""
        by_model: Dict[str, float] = defaultdict(float)
        for entry in product.entries:
            by_model[entry.model] += entry.cost
        return dict(by_model)
    
    def export_json(self, filepath: str):
        """Export all data to JSON."""
        data = {
            "exported_at": datetime.now().isoformat(),
            "total_entries": len(self.entries),
            "total_products": len(self.products),
            "entries": [
                {
                    "timestamp": e.timestamp.isoformat(),
                    "model": e.model,
                    "provider": e.provider,
                    "input_tokens": e.input_tokens,
                    "output_tokens": e.output_tokens,
                    "cost": e.cost,
                    "task_type": e.task_type,
                    "product_id": e.product_id
                }
                for e in self.entries
            ]
        }
        
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)


# === CONVENIENCE FUNCTIONS ===

_dashboard: Optional[CostDashboard] = None


def get_dashboard() -> CostDashboard:
    """Get or create global dashboard instance."""
    global _dashboard
    if _dashboard is None:
        _dashboard = CostDashboard()
    return _dashboard


# === EXAMPLE USAGE ===
if __name__ == "__main__":
    dashboard = CostDashboard()
    
    # Simulate product generation
    dashboard.start_product("landing-001", "landing_page")
    
    # Record some entries
    dashboard.record("gemini-2.0-flash", "google", 500, 200, 0.00005, "planning")
    dashboard.record("qwen3-coder-480b", "openrouter", 1000, 500, 0.0, "coding")
    dashboard.record("qwen3-coder-480b", "openrouter", 800, 400, 0.0, "coding")
    dashboard.record("gemini-2.0-flash", "google", 300, 150, 0.00003, "testing")
    
    dashboard.end_product("landing-001")
    
    # Generate report
    report = dashboard.generate_report()
    
    print("=== Cost Report ===")
    print(f"Total Cost: ${report.total_cost:.4f}")
    print(f"Total Requests: {report.total_requests}")
    print(f"Free Tier: {report.free_tier_percentage}%")
    print(f"\nBy Model: {report.by_model}")
    print(f"\nRecommendations:")
    for rec in report.recommendations:
        print(f"  {rec}")
    
    # Product summary
    summary = dashboard.get_product_summary("landing-001")
    print(f"\n=== Product Summary ===")
    print(f"Cost: ${summary['total_cost']:.4f}")
    print(f"Requests: {summary['total_requests']}")
    print(f"Duration: {summary['duration']}")
