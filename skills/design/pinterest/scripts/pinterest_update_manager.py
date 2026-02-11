#!/usr/bin/env python3
"""
Pinterest Update Manager - Semi-automatic update system for Pinterest boards.

Provides convenient CLI for:
- Adding new boards
- Refreshing existing boards (incremental)
- Creating project boards (merged analysis)
- Scheduled sync
"""

import sys
import json
from pathlib import Path
from typing import List, Dict, Optional
import argparse
from datetime import datetime
import subprocess


class PinterestUpdateManager:
    """Manager for Pinterest board updates"""
    
    def __init__(self):
        self.base_dir = Path.home() / '.gemini' / 'knowledge' / 'pinterest'
        self.cache_dir = self.base_dir / 'cache'
        self.analysis_dir = self.base_dir / 'analysis'
        self.config_file = self.base_dir / 'boards_config.json'
        
        # Load configuration
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """Load boards configuration"""
        if self.config_file.exists():
            with open(self.config_file) as f:
                return json.load(f)
        return {"boards": {}, "last_sync": None}
    
    def _save_config(self):
        """Save boards configuration"""
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def add_board(self, name: str, url: str, tier: str = "fast"):
        """Add a new board to configuration"""
        print(f"\n➕ Adding board: {name}")
        print(f"   URL: {url}")
        print(f"   Tier: {tier}")
        
        # Add to config
        self.config['boards'][name] = {
            "url": url,
            "tier": tier,
            "added_at": datetime.now().isoformat(),
            "last_scraped": None,
            "pin_count": 0
        }
        
        self._save_config()
        
        # Trigger scraping
        print(f"\n🔄 Starting scrape...")
        self._run_scraper(name, tier)
        
        print(f"✅ Board '{name}' added successfully")
    
    def refresh_board(self, name: str, incremental: bool = True):
        """Refresh existing board"""
        if name not in self.config['boards']:
            print(f"❌ Board '{name}' not found in configuration")
            return
        
        board_config = self.config['boards'][name]
        tier = board_config['tier']
        
        print(f"\n🔄 Refreshing board: {name}")
        print(f"   Incremental: {incremental}")
        print(f"   Tier: {tier}")
        
        # Run scraper
        self._run_scraper(name, tier, incremental=incremental)
        
        # Update last scraped time
        board_config['last_scraped'] = datetime.now().isoformat()
        self._save_config()
        
        print(f"✅ Board '{name}' refreshed")
    
    def create_project_board(self, project_name: str, source_boards: List[str], merge_analysis: bool = True):
        """Create a project board by merging multiple boards"""
        print(f"\n🎨 Creating project board: {project_name}")
        print(f"   Source boards: {', '.join(source_boards)}")
        
        # Verify source boards exist
        for board in source_boards:
            if board not in self.config['boards']:
                print(f"❌ Source board '{board}' not found")
                return
        
        # Create project board directory
        project_dir = self.cache_dir / project_name
        project_dir.mkdir(parents=True, exist_ok=True)
        
        # Merge analysis if requested
        if merge_analysis:
            merged_analysis = self._merge_analyses(source_boards)
            
            # Save merged analysis
            analysis_file = self.analysis_dir / f"{project_name}.json"
            analysis_file.parent.mkdir(parents=True, exist_ok=True)
            with open(analysis_file, 'w') as f:
                json.dump(merged_analysis, f, indent=2)
            
            print(f"   💾 Merged analysis saved to {analysis_file}")
        
        # Add to config
        self.config['boards'][project_name] = {
            "type": "project",
            "source_boards": source_boards,
            "created_at": datetime.now().isoformat(),
            "merged_analysis": merge_analysis
        }
        
        self._save_config()
        
        print(f"✅ Project board '{project_name}' created")
    
    def sync_all(self, tier: str = "fast"):
        """Sync all boards"""
        print(f"\n🔄 Syncing all boards (Tier: {tier})")
        
        for board_name in self.config['boards'].keys():
            board_config = self.config['boards'][board_name]
            
            # Skip project boards
            if board_config.get('type') == 'project':
                continue
            
            print(f"\n   Syncing: {board_name}")
            self.refresh_board(board_name, incremental=True)
        
        # Update last sync time
        self.config['last_sync'] = datetime.now().isoformat()
        self._save_config()
        
        print(f"\n✅ All boards synced")
    
    def view_status(self):
        """View sync status of all boards"""
        print(f"\n📊 Pinterest Boards Status")
        print(f"{'='*60}")
        
        for board_name, board_config in self.config['boards'].items():
            board_type = board_config.get('type', 'regular')
            last_scraped = board_config.get('last_scraped', 'Never')
            
            print(f"\n📌 {board_name} ({board_type})")
            print(f"   Last scraped: {last_scraped}")
            
            if board_type == 'project':
                sources = board_config.get('source_boards', [])
                print(f"   Sources: {', '.join(sources)}")
            else:
                tier = board_config.get('tier', 'unknown')
                pin_count = board_config.get('pin_count', 0)
                print(f"   Tier: {tier}")
                print(f"   Pins: {pin_count}")
        
        print(f"\n{'='*60}")
        print(f"Last full sync: {self.config.get('last_sync', 'Never')}")
    
    def _run_scraper(self, board_name: str, tier: str, incremental: bool = False):
        """Run Pinterest scraper for a board"""
        scraper_script = Path(__file__).parent / "pinterest_scraper_playwright.py"
        
        cmd = [
            "python3", str(scraper_script),
            "--profile", "deushareAI",
            "--boards", board_name,
            "--tier", tier,
            "--download-images"
        ]
        
        try:
            subprocess.run(cmd, check=True)
        except subprocess.CalledProcessError as e:
            print(f"❌ Scraper failed: {e}")
    
    def _merge_analyses(self, source_boards: List[str]) -> Dict:
        """Merge analyses from multiple boards"""
        merged = {
            "source_boards": source_boards,
            "merged_at": datetime.now().isoformat(),
            "color_palettes": [],
            "motion_patterns": [],
            "total_images": 0
        }
        
        for board_name in source_boards:
            analysis_file = self.analysis_dir / f"{board_name}.json"
            
            if analysis_file.exists():
                with open(analysis_file) as f:
                    board_analysis = json.load(f)
                
                # Merge color palettes
                if 'tokens' in board_analysis:
                    for token in board_analysis['tokens']:
                        if 'colors' in token:
                            merged['color_palettes'].append({
                                "source_board": board_name,
                                "colors": token['colors']
                            })
                
                merged['total_images'] += board_analysis.get('total_images', 0)
        
        return merged
    
    def interactive_mode(self):
        """Interactive CLI mode"""
        while True:
            print(f"\n{'='*60}")
            print("Pinterest Update Manager")
            print(f"{'='*60}")
            print("1. Add new board")
            print("2. Refresh existing board")
            print("3. Create project board")
            print("4. View sync status")
            print("5. Sync all boards")
            print("6. Exit")
            print(f"{'='*60}")
            
            choice = input("\nYour choice: ").strip()
            
            if choice == "1":
                name = input("Enter board name: ").strip()
                url = input("Enter Pinterest URL: ").strip()
                tier = input("Select tier (fast/medium/deep) [fast]: ").strip() or "fast"
                self.add_board(name, url, tier)
            
            elif choice == "2":
                name = input("Enter board name: ").strip()
                incremental = input("Incremental update? (y/n) [y]: ").strip().lower() != 'n'
                self.refresh_board(name, incremental)
            
            elif choice == "3":
                project_name = input("Enter project name: ").strip()
                sources = input("Enter source boards (comma-separated): ").strip().split(',')
                sources = [s.strip() for s in sources]
                merge = input("Merge analysis? (y/n) [y]: ").strip().lower() != 'n'
                self.create_project_board(project_name, sources, merge)
            
            elif choice == "4":
                self.view_status()
            
            elif choice == "5":
                tier = input("Select tier (fast/medium/deep) [fast]: ").strip() or "fast"
                self.sync_all(tier)
            
            elif choice == "6":
                print("\n👋 Goodbye!")
                break
            
            else:
                print("❌ Invalid choice")


def main():
    parser = argparse.ArgumentParser(description="Pinterest Update Manager")
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Add board command
    add_parser = subparsers.add_parser('add-board', help='Add a new board')
    add_parser.add_argument('--name', required=True)
    add_parser.add_argument('--url', required=True)
    add_parser.add_argument('--tier', choices=['fast', 'medium', 'deep'], default='fast')
    
    # Refresh board command
    refresh_parser = subparsers.add_parser('refresh-board', help='Refresh existing board')
    refresh_parser.add_argument('--name', required=True)
    refresh_parser.add_argument('--incremental', action='store_true')
    
    # Create project board command
    project_parser = subparsers.add_parser('create-project-board', help='Create project board')
    project_parser.add_argument('--project', required=True)
    project_parser.add_argument('--boards', required=True, help='Comma-separated board names')
    project_parser.add_argument('--merge-analysis', action='store_true')
    
    # Sync all command
    sync_parser = subparsers.add_parser('sync-all', help='Sync all boards')
    sync_parser.add_argument('--tier', choices=['fast', 'medium', 'deep'], default='fast')
    
    # View status command
    subparsers.add_parser('view-status', help='View sync status')
    
    # Interactive mode command
    subparsers.add_parser('interactive', help='Interactive mode')
    
    args = parser.parse_args()
    
    manager = PinterestUpdateManager()
    
    if args.command == 'add-board':
        manager.add_board(args.name, args.url, args.tier)
    elif args.command == 'refresh-board':
        manager.refresh_board(args.name, args.incremental)
    elif args.command == 'create-project-board':
        boards = [b.strip() for b in args.boards.split(',')]
        manager.create_project_board(args.project, boards, args.merge_analysis)
    elif args.command == 'sync-all':
        manager.sync_all(args.tier)
    elif args.command == 'view-status':
        manager.view_status()
    elif args.command == 'interactive':
        manager.interactive_mode()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
