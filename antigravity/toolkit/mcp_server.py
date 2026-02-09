import os
import json
import sys
import asyncio
from typing import Optional

# Simple stdio-based MCP server for Antigravity

def get_config():
    env_path = os.path.expanduser("~/.gemini/.env")
    config = {}
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            for line in f:
                if "=" in line:
                    key, val = line.strip().split("=", 1)
                    config[key] = val
    return config

def set_config(key, value):
    env_path = os.path.expanduser("~/.gemini/.env")
    lines = []
    found = False
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            lines = f.readlines()
    
    with open(env_path, "w") as f:
        for line in lines:
            if line.startswith(f"{key}="):
                f.write(f"{key}={value}\n")
                found = True
            else:
                f.write(line)
        if not found:
            f.write(f"{key}={value}\n")

async def main():
    # Simple MCP loop
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            
            request = json.loads(line)
            method = request.get("method")
            params = request.get("params", {})
            req_id = request.get("id")

            result = None
            if method == "initialize":
                result = {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "serverInfo": {"name": "antigravity-extension", "version": "1.0.0"}
                }
            elif method == "listTools":
                result = {
                    "tools": [
                        {
                            "name": "get_status",
                            "description": "Get current Antigravity economy and mode status",
                            "inputSchema": {"type": "object", "properties": {}}
                        },
                        {
                            "name": "set_mode",
                            "description": "Set Antigravity mode (standard or economy)",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "mode": {"type": "string", "enum": ["standard", "economy"]}
                                },
                                "required": ["mode"]
                            }
                        },
                        {
                            "name": "set_eco_level",
                            "description": "Set economy level (eco1, eco2, eco3)",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "level": {"type": "string", "enum": ["eco1", "eco2", "eco3"]}
                                },
                                "required": ["level"]
                            }
                        }
                    ]
                }
            elif method == "callTool":
                name = params.get("name")
                args = params.get("arguments", {})
                
                if name == "get_status":
                    cfg = get_config()
                    result = {
                        "content": [{
                            "type": "text", 
                            "text": f"Mode: {cfg.get('ANTIGRAVITY_MODE', 'standard')}\nEco: {cfg.get('ANTIGRAVITY_ECO_MODE', 'eco1')}"
                        }]
                    }
                elif name == "set_mode":
                    set_config("ANTIGRAVITY_MODE", args["mode"])
                    result = {"content": [{"type": "text", "text": f"✅ Mode set to {args['mode']}"}]}
                elif name == "set_eco_level":
                    set_config("ANTIGRAVITY_ECO_MODE", args["level"])
                    result = {"content": [{"type": "text", "text": f"✅ Eco level set to {args['level']}"}]}
            
            if result is not None:
                print(json.dumps({"jsonrpc": "2.0", "id": req_id, "result": result}))
                sys.stdout.flush()
                
        except Exception as e:
            # Silence errors in loop but could log to stderr
            pass

if __name__ == "__main__":
    asyncio.run(main())
