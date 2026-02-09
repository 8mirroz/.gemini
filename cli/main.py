#!/usr/bin/env python3
"""
Antigravity CLI with Ralph Loop
"""

import asyncio
import argparse
import sys
import os

# Add parent directory to path so we can import from toolkit
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.orchestrator import Orchestrator, parse_ralph_flag
from utils.lifecycle import LifecycleManager
from utils.token_tracker import TokenTracker
from utils.ralph_loop import RalphLoop, RalphMode
from dotenv import load_dotenv

# Load .env from .gemini root
current_dir = os.path.dirname(os.path.abspath(__file__))
# cli -> .gemini -> .env
env_path = os.path.abspath(os.path.join(current_dir, '../.env'))
load_dotenv(env_path)

async def cmd_generate(args):
    task = ' '.join(args.task)
    ralph_mode = parse_ralph_flag(sys.argv)
    gen_mode = getattr(args, 'mode', None)  # ui, agentic, or None (auto)
    
    print(f"🚀 Generating: {task}")
    if gen_mode:
        print(f"   Mode: {gen_mode}")
    if ralph_mode:
        print(f"   Ralph Mode: {ralph_mode}")
    
    tracker = TokenTracker()
    
    # Handle Economy Mode
    if getattr(args, 'economy', False):
        os.environ['ANTIGRAVITY_MODE'] = 'economy'
        print("   💡 Economy Mode Enabled")

    orchestrator = Orchestrator(enable_minimal_loop=(ralph_mode is None), tracker=tracker)
    
    context = {'mode': gen_mode} if gen_mode else None
    result = await orchestrator.execute(task, ralph_mode=ralph_mode, context=context)
    
    print("\n" + "="*70)
    print("GENERATED CODE:")
    print("="*70)
    print(result['code'])
    print("="*70)
    
    tracker.show_ralph_dashboard()

async def cmd_fix(args):
    file_path = args.file
    ralph_mode = parse_ralph_flag(sys.argv) or 'standard'
    
    print(f"🔧 Fixing: {file_path} (Mode: {ralph_mode})")
    
    try:
        with open(file_path, 'r') as f:
            code = f.read()
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        return

    mode = RalphMode.STANDARD
    if ralph_mode == 'minimal':
        mode = RalphMode.MINIMAL
    elif ralph_mode == 'deep':
        mode = RalphMode.DEEP
    
    ralph = RalphLoop(mode=mode)
    
    result = await ralph.run(
        initial_code=code,
        acceptance_criteria={'build_success': True, 'lint_pass': True},
        context={'file_path': file_path}
    )
    
    if result.success:
        with open(file_path, 'w') as f:
            f.write(result.final_code)
        print(f"✓ Fixed and saved to {file_path}")
    else:
        print(f"⚠ Partial fix. Saving anyway for review.")
        with open(file_path, 'w') as f:
            f.write(result.final_code)

def cmd_test(args):
    lifecycle = LifecycleManager(os.getcwd())
    lifecycle.run_tests()

def cmd_rollback(args):
    lifecycle = LifecycleManager(os.getcwd())
    lifecycle.rollback()

async def cmd_skills(args):
    from utils.skills.manager import SkillManager
    manager = SkillManager()
    skills = manager.list_skills()
    print("\n🛠️  Available Skills:")
    print("-" * 30)
    for s in skills:
        print(f"🔹 {s['name']}: {s['description']}")
    print("-" * 30)

async def cmd_config(args):
    """Manage Antigravity settings in .env"""
    env_vars = {
        'mode': 'ANTIGRAVITY_MODE',
        'eco': 'ANTIGRAVITY_ECO_MODE'
    }
    
    if args.action == 'set':
        var_name = env_vars.get(args.key)
        if not var_name:
            print(f"❌ Unknown setting: {args.key}. Available: mode, eco")
            return
        
        # Update .env file
        from dotenv import set_key
        set_key(env_path, var_name, args.value)
        print(f"✅ Setting {var_name} to {args.value}")
        
    elif args.action == 'show':
        print("\n⚙️  Current Configuration:")
        print(f"🔹 Mode: {os.getenv('ANTIGRAVITY_MODE', 'standard')}")
        print(f"🔹 Eco Level: {os.getenv('ANTIGRAVITY_ECO_MODE', 'eco1')}")
        print(f"🔹 Local Model: {os.getenv('LOCAL_MODEL_NAME', 'qwen2.5-coder:7b')}")

async def cmd_info(args):
    print(f"🚀 Antigravity Codez CLI")
    print(f"Version: 1.0.0-deepmind-alpha")
    print(f"Current Mode: {os.getenv('ANTIGRAVITY_MODE', 'standard').upper()}")
    print(f"Base Path: {os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}")
    print(f"Global Rules: /Users/user/.gemini/rules")
    print(f"Skills Dir: /Users/user/.gemini/skills")
    
    proxy = os.getenv('GLOBAL_PROXY')
    if proxy:
        print(f"🌐 Proxy: {proxy[:15]}... (ACTIVE)")
    else:
        print(f"🌐 Proxy: NOT CONFIGURED")

    from utils.token_tracker import TokenTracker
    tracker = TokenTracker()
    print(f"\n📊 Total Session Cost: ${tracker.total_cost:.4f}")

def main():
    parser = argparse.ArgumentParser(prog='antigravity')
    subparsers = parser.add_subparsers(dest='command', required=True)
    
    # Generate
    p_gen = subparsers.add_parser('generate', aliases=['gen'])
    p_gen.add_argument('task', nargs='+', help='Task description')
    p_gen.add_argument('--mode', choices=['ui', 'agentic', 'consilium', 'swarm', 'auto'], default=None,
                       help='Generation mode: ui (Kimi), agentic (OpenCode), consilium (Board of Agents), swarm (Deep Reasoning), auto (keyword-based)')
    p_gen.add_argument('--with-loop', nargs='?', const='standard', help='Enable Ralph Loop')
    p_gen.add_argument('--economy', action='store_true', help='Economy Mode: Prioritize local and free models')
    p_gen.set_defaults(func=cmd_generate)
    
    # Test
    p_test = subparsers.add_parser('test')
    p_test.set_defaults(func=cmd_test)
    
    # Rollback
    p_roll = subparsers.add_parser('rollback')
    p_roll.set_defaults(func=cmd_rollback)
    
    # Fix
    p_fix = subparsers.add_parser('fix')
    p_fix.add_argument('file', help='File to fix')
    p_fix.add_argument('--with-loop', nargs='?', const='standard', help='Enable Ralph Loop')
    p_fix.set_defaults(func=cmd_fix)
    
    # Skills
    p_skills = subparsers.add_parser('skills')
    p_skills.set_defaults(func=cmd_skills)
    
    # Info
    p_info = subparsers.add_parser('info')
    p_info.set_defaults(func=cmd_info)
    
    # Config
    p_config = subparsers.add_parser('config')
    conf_subs = p_config.add_subparsers(dest='action', required=True)
    
    p_set = conf_subs.add_parser('set')
    p_set.add_argument('key', choices=['mode', 'eco'])
    p_set.add_argument('value')
    
    p_show = conf_subs.add_parser('show')
    p_config.set_defaults(func=cmd_config)
    
    args, unknown = parser.parse_known_args()
    
    if hasattr(args, 'func'):
        asyncio.run(args.func(args))
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
