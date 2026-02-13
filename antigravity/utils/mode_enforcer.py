
import os
import sys
import subprocess
import re

def get_git_diff_stats():
    try:
        # Get list of changed files
        files = subprocess.check_output(["git", "diff", "--name-only", "HEAD"], text=True).splitlines()
        # Get lines changed
        stats = subprocess.check_output(["git", "diff", "--shortstat", "HEAD"], text=True)
        return files, stats
    except subprocess.CalledProcessError:
        return [], ""

def detect_mode(commit_msg=""):
    files, stats = get_git_diff_stats()
    
    # Critical files trigging Thorough Mode
    critical_patterns = [
        r"config/.*", r"auth/.*", r".*\.env.*", r"security/.*", 
        r"antigravity/core/.*"
    ]
    
    # 1. Check for Thorough Mode triggers
    for file in files:
        for pattern in critical_patterns:
            if re.match(pattern, file):
                print(f"🔒 Critical file touched: {file} -> Thorough Mode enforced.")
                return "thorough"
    
    if "refactor" in commit_msg.lower() or "architect" in commit_msg.lower():
         return "thorough"

    # 2. Check for Fast Mode eligibility
    # Simple logic: < 3 files, known safe extensions, no keywords
    safe_extensions = [".md", ".txt", ".json", ".css"]
    is_safe_ext = all(any(f.endswith(ext) for ext in safe_extensions) for f in files)
    
    if len(files) < 3 and is_safe_ext:
        print("⚡ Small change in safe files -> Fast Mode.")
        return "fast"

    # 3. Default to Balanced
    print("⚖️ Standard complexity -> Balanced Mode.")
    return "balanced"

def enforce_mode(mode):
    os.environ["AGENT_MODE"] = mode
    print(f"✅ AGENT_MODE set to: {mode}")
    
    if mode == "fast":
        # Additional checks for Fast mode
        # Example: prohibit large deletions
        pass

if __name__ == "__main__":
    msg = sys.argv[1] if len(sys.argv) > 1 else ""
    mode = detect_mode(msg)
    enforce_mode(mode)
