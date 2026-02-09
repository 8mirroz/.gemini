import subprocess
import os
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger("NeoCodez")

class CodezClient:
    """
    Wrapper for OpenAI Codez CLI.
    Enables code generation and editing directly from the Neo Conductor.
    """
    def __init__(self):
        self.api_key = os.getenv("CODEZ_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.cli_path = "/Users/user/.gemini/node_modules/.bin/codex" # Absolute path to local install

    def generate(self, prompt: str, context_file: Optional[str] = None) -> Dict[str, Any]:
        """
        Generates code using Codez CLI.
        """
        logger.info(f"Generating code with Codez: {prompt[:50]}...")
        
        try:
            cmd = [self.cli_path, "generate", prompt]
            if context_file and os.path.exists(context_file):
                cmd.extend(["--file", context_file])
            
            # Run CLI command
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                timeout=60,
                env={**os.environ, "CODEZ_API_KEY": self.api_key} if self.api_key else None
            )
            
            if result.returncode != 0:
                logger.error(f"Codez CLI Error: {result.stderr}")
                return {"error": result.stderr}
                
            return {
                "content": result.stdout,
                "model": "gpt-5.3-codez",
                "status": "success"
            }
            
        except FileNotFoundError:
            logger.error("Codez CLI not found in PATH.")
            return {"error": "Codez CLI not installed"}
        except Exception as e:
            logger.error(f"Codez execution failed: {e}")
            return {"error": str(e)}

    def is_available(self) -> bool:
        """Checks if Codez CLI is installed and configured."""
        try:
            subprocess.run([self.cli_path, "--version"], capture_output=True, check=True)
            return True
        except:
            return False
