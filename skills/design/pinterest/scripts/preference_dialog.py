#!/usr/bin/env python3
"""
Pinterest Preference Dialog - Interactive system for refining user design preferences.

Uses decision tree approach to understand what specific elements the user likes.
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
import argparse


@dataclass
class PreferenceScore:
    """User preference score for a design element"""
    element_type: str  # color, typography, layout, animation
    element_value: str  # specific value (e.g., "#1A1A2E", "SF Pro", "grid-3col")
    score: float  # 0.0 to 1.0
    board_source: str
    user_feedback: Optional[str] = None


class PreferenceDialog:
    """Interactive dialog for preference refinement"""
    
    def __init__(self, board_name: str):
        self.board_name = board_name
        self.cache_path = Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'cache' / board_name
        self.analysis_path = Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'analysis' / f"{board_name}.json"
        self.prefs_path = Path.home() / '.gemini' / 'knowledge' / 'pinterest' / 'user_preferences.json'
        self.preferences = self._load_existing_preferences()
    
    def _load_existing_preferences(self) -> Dict:
        """Load existing preferences or create new"""
        if self.prefs_path.exists():
            with open(self.prefs_path) as f:
                return json.load(f)
        return {"boards": {}, "global": {}, "last_updated": None}
    
    def _load_analysis_results(self) -> Optional[Dict]:
        """Load analysis results for the board"""
        if not self.analysis_path.exists():
            print(f"❌ Analysis not found for board '{self.board_name}'")
            print(f"   Run: python3 analyze_board.py --board {self.board_name}")
            return None
        
        with open(self.analysis_path) as f:
            return json.load(f)
    
    def run_dialog(self):
        """Execute interactive preference dialog"""
        print(f"\n{'='*60}")
        print(f"  Pinterest Preference Refinement: {self.board_name}")
        print(f"{'='*60}\n")
        
        analysis = self._load_analysis_results()
        if not analysis:
            return
        
        # Extract top patterns
        tokens = analysis.get('tokens', [])
        if not tokens:
            print("⚠️  No design tokens found in analysis")
            return
        
        # Color preferences
        self._ask_color_preferences(tokens)
        
        # Save preferences
        self._save_preferences()
        
        print(f"\n✅ Preferences saved to {self.prefs_path}")
        print(f"   Total preferences: {self._count_total_prefs()}")
    
    def _ask_color_preferences(self, tokens: List[Dict]):
        """Ask about color preferences"""
        print("🎨  Color Preference Refinement\n")
        
        # Get unique color schemes
        schemes = set()
        dominant_colors = []
        
        for token in tokens[:10]:  # Limit to top 10
            colors = token.get('colors', {})
            scheme = colors.get('scheme_type', 'unknown')
            dominant = colors.get('dominant_color', '')
            
            schemes.add(scheme)
            if dominant:
                dominant_colors.append({
                    'color': dominant,
                    'scheme': scheme,
                    'source': token.get('image_source', 'unknown')
                })
        
        # Ask about scheme preference
        print(f"Я нашел следующие цветовые схемы: {', '.join(schemes)}")
        print("\nКакая схема вам нравится больше всего?")
        for i, scheme in enumerate(schemes, 1):
            print(f"  {i}. {scheme}")
        
        try:
            choice = input("\nВаш выбор (номер или название): ").strip()
            if choice.isdigit():
                preferred_scheme = list(schemes)[int(choice) - 1]
            else:
                preferred_scheme = choice
            
            # Save preference
            self._update_preference(
                'color_scheme',
                preferred_scheme,
                0.9,
                f"User selected {preferred_scheme} from available schemes"
            )
            
        except (ValueError, IndexError):
            print("⚠️  Invalid choice, skipping...")
        
        # Ask about specific colors
        print(f"\nПоказываю топ-5 доминирующих цветов:\n")
        for i, color_data in enumerate(dominant_colors[:5], 1):
            print(f"  {i}. {color_data['color']} ({color_data['scheme']}) - {color_data['source']}")
        
        print("\nКакие цвета вам нравятся? (введите номера через запятую, например: 1,3,5)")
        try:
            choices = input("Ваш выбор: ").strip()
            selected_indices = [int(x.strip()) - 1 for x in choices.split(',')]
            
            for idx in selected_indices:
                if 0 <= idx < len(dominant_colors):
                    color = dominant_colors[idx]['color']
                    self._update_preference(
                        'color_palette',
                        color,
                        0.85,
                        f"User selected from visual examples"
                    )
            
            print(f"✓ Saved {len(selected_indices)} color preferences")
            
        except (ValueError, IndexError):
            print("⚠️  Invalid input, skipping...")
    
    def _update_preference(self, category: str, value: str, score: float, feedback: str):
        """Update or create a preference"""
        board_prefs = self.preferences['boards'].setdefault(self.board_name, {})
        category_prefs = board_prefs.setdefault(category, [])
        
        # Check if already exists
        for pref in category_prefs:
            if pref['value'] == value:
                pref['score'] = max(pref['score'], score)  # Keep highest score
                pref['feedback'] = feedback
                return
        
        # Add new preference
        category_prefs.append({
            'value': value,
            'score': score,
            'feedback': feedback
        })
    
    def _save_preferences(self):
        """Save preferences to JSON"""
        from datetime import datetime
        self.preferences['last_updated'] = datetime.now().isoformat()
        
        self.prefs_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.prefs_path, 'w') as f:
            json.dump(self.preferences, f, indent=2)
    
    def _count_total_prefs(self) -> int:
        """Count total number of preferences"""
        count = 0
        for board_data in self.preferences['boards'].values():
            for category_data in board_data.values():
                count += len(category_data)
        return count


def main():
    parser = argparse.ArgumentParser(description="Interactive preference refinement dialog")
    parser.add_argument('--board', required=True, help='Board name to refine preferences for')
    
    args = parser.parse_args()
    
    dialog = PreferenceDialog(args.board)
    dialog.run_dialog()


if __name__ == "__main__":
    main()
