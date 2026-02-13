
import os
import subprocess
import json

DEFAULT_MODEL = "kimi-k2.5"
FALLBACK_MODEL = "gemini-flash"

def check_cli_tool(tool_name):
    try:
        subprocess.run([tool_name, "--version"], capture_output=True, check=True)
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        return False

def construct_command(prompt, mode="thinking", file_path=None):
    base_cmd = ["kimi", "chat"]
    
    if mode == "thinking":
        base_cmd.extend(["--model", "k2.5-thinking"])
    elif mode == "agent":
        base_cmd.extend(["--agent", "auto"])
    elif mode == "swarm":
        base_cmd.extend(["--swarm", "max-agents=10"])
    
    if file_path:
        base_cmd.extend(["--file", file_path])
        
    base_cmd.append(prompt)
    return base_cmd

def execute_kimi(prompt, mode="thinking"):
    # 1. Check CLI availability
    if check_cli_tool("kimi"):
        cmd = construct_command(prompt, mode)
        print(f"🚀 Running Kimi CLI: {' '.join(cmd)}")
        try:
             result = subprocess.run(cmd, capture_output=True, text=True, check=True)
             return result.stdout
        except subprocess.CalledProcessError as e:
             print(f"⚠️ CLI execution failed: {e}")
             # Fallback logic here
    
    # 2. Fallback to API (simulated)
    print(f"⚠️ API Fallback: Sending prompt to {FALLBACK_MODEL}...")
    return f"Response from fallback model ({FALLBACK_MODEL}) for prompt: {prompt[:50]}..."

if __name__ == "__main__":
    import sys
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Hello Kimi"
    mode = sys.argv[2] if len(sys.argv) > 2 else "thinking"
    
    response = execute_kimi(prompt, mode)
    print(response)
