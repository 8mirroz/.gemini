"""
Token Tracker for Ralph Loop
"""

import logging
from datetime import datetime
from typing import Dict, List, Optional, Any

class TokenTracker:
    """Tracks token usage and costs for Ralph Loop"""
    
    # Pricing (Feb 2026, USD per 1M tokens) - Estimated
    MODELS_PRICING = {
        'gemini-2.0-flash': {'input': 0.10, 'output': 0.40},
        'gemini-2.0-flash-lite': {'input': 0.05, 'output': 0.20},
        'gemini-2.0-pro': {'input': 0.50, 'output': 1.50},
        'gemini-1.5-pro': {'input': 1.25, 'output': 5.00},
        'gemini-1.5-flash': {'input': 0.075, 'output': 0.30},
    }
    
    def __init__(self):
        self.total_tokens = {'input': 0, 'output': 0}
        self.total_cost = 0.0
        self.calls = 0
        
        # Ralph Loop tracking
        self.ralph_sessions: List[Dict[str, Any]] = []
        self.current_session: Optional[Dict[str, Any]] = None
    
    def select_optimal_model(self, task_complexity: str = "medium") -> str:
        """Dynamic model selection"""
        if task_complexity == "simple":
            return "gemini-2.0-flash-lite"
        elif task_complexity == "complex":
            return "gemini-2.0-pro"
        return "gemini-2.0-flash"
    
    def calculate_cost(self, model: str, input_tokens: int, output_tokens: int) -> float:
        """Calculate cost of a call"""
        pricing = self.MODELS_PRICING.get(model, self.MODELS_PRICING['gemini-2.0-flash'])
        cost = (input_tokens * pricing['input'] + output_tokens * pricing['output']) / 1_000_000
        return round(cost, 6)
    
    def start_ralph_session(self, mode: str):
        """Start a Ralph session"""
        self.current_session = {
            'mode': mode,
            'start_time': datetime.now(),
            'iterations': [],
            'total_cost': 0.0,
            'total_tokens': {'input': 0, 'output': 0}
        }
    
    def record_ralph_iteration(self, iteration: int, model: str, input_tokens: int, output_tokens: int):
        """Record a Ralph iteration"""
        if not self.current_session:
            return
        
        cost = self.calculate_cost(model, input_tokens, output_tokens)
        
        self.current_session['iterations'].append({
            'iteration': iteration,
            'model': model,
            'input_tokens': input_tokens,
            'output_tokens': output_tokens,
            'cost': cost,
            'timestamp': datetime.now()
        })
        
        self.current_session['total_cost'] += cost
        self.current_session['total_tokens']['input'] += input_tokens
        self.current_session['total_tokens']['output'] += output_tokens
        
        # Update global stats
        self.total_cost += cost
        self.total_tokens['input'] += input_tokens
        self.total_tokens['output'] += output_tokens
        self.calls += 1
    
    def end_ralph_session(self, exit_reason: str, success: bool):
        """End a Ralph session"""
        if not self.current_session:
            return
        
        self.current_session['end_time'] = datetime.now()
        self.current_session['duration_ms'] = (
            self.current_session['end_time'] - self.current_session['start_time']
        ).total_seconds() * 1000
        self.current_session['exit_reason'] = exit_reason
        self.current_session['success'] = success
        
        self.ralph_sessions.append(self.current_session)
        self.current_session = None
    
    def show_ralph_dashboard(self):
        """Dashboard for Ralph Loop"""
        if not self.ralph_sessions:
            print("No Ralph sessions recorded")
            return
        
        print("\n" + "=" * 70)
        print("RALPH LOOP DASHBOARD")
        print("=" * 70)
        
        total_sessions = len(self.ralph_sessions)
        successful_sessions = sum(1 for s in self.ralph_sessions if s['success'])
        
        print(f"Total Sessions: {total_sessions}")
        print(f"Successful: {successful_sessions} ({successful_sessions/total_sessions*100:.0f}%)" if total_sessions > 0 else "Successful: 0 (0%)")
        print(f"Total Cost: ${sum(s['total_cost'] for s in self.ralph_sessions):.4f}")
        avg_cost = sum(s['total_cost'] for s in self.ralph_sessions)/total_sessions if total_sessions > 0 else 0
        print(f"Avg Cost/Session: ${avg_cost:.4f}")
        
        print("\n" + "-" * 70)
        print("RECENT SESSIONS:")
        print("-" * 70)
        
        for session in self.ralph_sessions[-5:]:
            status = "✓" if session['success'] else "✗"
            duration_sec = session.get('duration_ms', 0) / 1000
            print(f"{status} {session['mode']:8} | "
                  f"{len(session['iterations'])} iters | "
                  f"${session['total_cost']:.4f} | "
                  f"{duration_sec:.1f}s | "
                  f"{session['exit_reason']}")
        
        print("=" * 70 + "\n")
