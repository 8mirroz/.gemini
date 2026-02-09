import os
import json
from pathlib import Path
from typing import Dict, Any, Optional

class NeoConfig:
    """
    Configuration manager for the Neo Algorithm.
    Loads settings from environment variables and configuration files.
    """
    def __init__(self):
        self.base_dir = Path(os.path.expanduser("~/.gemini"))
        self.antigravity_dir = self.base_dir / "antigravity"
        self.mcp_config_path = self.base_dir / "mcp_config.json"
        self.agent_config_path = self.base_dir / "gemini-agent-configuration-age-kSTLWON.SxWfAN7aD7tFPA.md" # Placeholder
        
        self.model_settings = self._load_model_settings()
        self.mcp_settings = self._load_mcp_settings()
        
    def _load_model_settings(self) -> Dict[str, Any]:
        """
        Loads model settings based on ANTIGRAVITY_MODE and ANTIGRAVITY_ECO_MODE.
        """
        mode = os.getenv("ANTIGRAVITY_MODE", "standard").lower()
        eco_level = os.getenv("ANTIGRAVITY_ECO_MODE", "eco1").lower()

        # Default (Standard/Paid)
        settings = {
            "planning_model": "gemini-2.0-pro-exp-0205",
            "coding_model": "claude-3-5-sonnet",
            "research_model": "sonar-pro",
            "fast_model": "gemini-2.0-flash-exp",
            "fallback_model": "gpt-4o-mini",
            "codez_model": "gpt-5.3-codez"
        }

        if mode == "economy":
            if eco_level == "eco1": # Hybrid
                settings.update({
                    "planning_model": "gemini-2.0-flash-thinking-exp-1219",
                    "coding_model": "qwen-2.5-coder-32b-instruct"
                })
            elif eco_level == "eco2": # Strictly Free
                settings.update({
                    "planning_model": "gemini-2.0-flash-exp",
                    "coding_model": "qwen-2.5-coder-32b-instruct",
                    "research_model": "sonar-small",
                    "codez_model": "gpt-5.3-codez" # CLI uses its own key, kept as is
                })
            elif eco_level == "eco3": # Local First
                settings.update({
                    "planning_model": "llama-3-70b-instruct", # Hypothetical local model
                    "coding_model": "deepseek-coder-v2-lite",
                    "fast_model": "llama-3-8b"
                })

        return settings

    def _load_mcp_settings(self) -> Dict[str, Any]:
        """
        Loads MCP configuration from mcp_config.json.
        """
        if self.mcp_config_path.exists():
            try:
                with open(self.mcp_config_path, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print(f"Error decoding {self.mcp_config_path}. Using empty config.")
                return {}
        return {}

    def get_model(self, task_type: str) -> str:
        """
        Returns the appropriate model for a given task type.
        """
        if task_type == "planning":
            return self.model_settings["planning_model"]
        elif task_type == "coding":
            return self.model_settings["coding_model"]
        elif task_type == "research":
            return self.model_settings["research_model"]
        elif task_type == "codez":
            return self.model_settings["codez_model"]
        else:
            return self.model_settings["fast_model"]

config = NeoConfig()
