
import os
import re
import shutil
import sys
import yaml

TARGET_FILE = os.path.expanduser("~/.gemini/antigravity/bin/config.yaml")
BACKUP_DIR = os.path.expanduser("~/.gemini/.backups")

def create_backup(filepath):
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
    filename = os.path.basename(filepath)
    backup_path = os.path.join(BACKUP_DIR, f"{filename}.bak")
    shutil.copy2(filepath, backup_path)
    print(f"Backup created at: {backup_path}")
    return backup_path

def safe_update_yaml(filepath):
    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        return False

    with open(filepath, "r") as f:
        content = f.read()

    # Regex to find the risky API key pattern
    # Looking for: api-keys:\n  - "sk-proj-..."
    pattern = r'(api-keys:\s*\n\s*-\s*")sk-proj-[^"]+(")'
    replacement = r'\1$OPENAI_API_KEY\2'
    
    new_content = re.sub(pattern, replacement, content)

    if new_content == content:
        print("No changes needed or pattern not found.")
        # Check if already safe to avoid false positive
        if "$OPENAI_API_KEY" in content:
             print("File already contains $OPENAI_API_KEY. Safe.")
             return True
        return False

    # Validation
    try:
        yaml.safe_load(new_content)
        print("YAML syntax validation passed.")
    except yaml.YAMLError as e:
        print(f"Error: Invalid YAML syntax generated: {e}")
        return False

    create_backup(filepath)

    with open(filepath, "w") as f:
        f.write(new_content)
    
    print(f"Successfully updated {filepath}")
    return True

if __name__ == "__main__":
    success = safe_update_yaml(TARGET_FILE)
    if not success:
        sys.exit(1)
