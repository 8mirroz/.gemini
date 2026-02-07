"""
Skill Manager for Antigravity Codex CLI
"""

import os
import yaml
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

@dataclass
class Skill:
    name: str
    description: str
    path: str
    content: str
    metadata: Dict[str, Any]

class SkillManager:
    def __init__(self, skills_dir: str = "/Users/user/.gemini/skills"):
        self.skills_dir = skills_dir
        self.skills: Dict[str, Skill] = {}
        self.load_skills()

    def load_skills(self):
        """Recursively load skills from the skills directory"""
        if not os.path.exists(self.skills_dir):
            return

        for root, dirs, files in os.walk(self.skills_dir):
            for file in files:
                if file.endswith((".md", ".txt")):
                    path = os.path.join(root, file)
                    skill = self._parse_skill_file(path)
                    if skill:
                        # Use relative path as name if it's a sub-skill
                        rel_path = os.path.relpath(path, self.skills_dir)
                        name = rel_path.replace("/", ".").rsplit(".", 1)[0]
                        self.skills[name] = skill

    def _parse_skill_file(self, path: str) -> Optional[Skill]:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Simple metadata extraction if present (YAML frontmatter)
            metadata = {}
            if content.startswith("---"):
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    try:
                        metadata = yaml.safe_load(parts[1]) or {}
                        content = parts[2].strip()
                    except:
                        pass
            
            # Default name and description
            name = metadata.get("name", os.path.basename(path).rsplit(".", 1)[0])
            description = metadata.get("description", content.split("\n")[0] if content else "No description")
            
            return Skill(
                name=name,
                description=description,
                path=path,
                content=content,
                metadata=metadata
            )
        except Exception:
            return None

    def get_skill(self, name: str) -> Optional[Skill]:
        return self.skills.get(name)

    def list_skills(self) -> List[Dict[str, str]]:
        return [{"name": name, "description": s.description} for name, s in self.skills.items()]

    def get_system_prompt_extension(self) -> str:
        """Generate a system prompt extension describing available skills"""
        if not self.skills:
            return ""
        
        prompt = "\nAvailable Specialized Skills:\n"
        for name, skill in self.skills.items():
            prompt += f"- {name}: {skill.description}\n"
        prompt += "\nYou can request to use these skills for specialized tasks."
        return prompt
