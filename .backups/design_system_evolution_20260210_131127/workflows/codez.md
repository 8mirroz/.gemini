---
description: Codez Orchestration Workflow (Primary CLI for development)
---

# Codez Orchestration Workflow

## Purpose
Use the `codez` command as the main entry point for agentic development, debugging, and multi-agent coordination. This ensures logic is processed through the Ralph Loop and is skill-aware.

---

## 🌪️ Workflow Steps

### 1. Codez-Generate (New Features)
// turbo
```bash
codez generate "Implement a task queue in Python with Redis support"
```
- **Action**: Orchestrator plans with `PlannerAgent`.
- **Reasoning**: `Consilium` (Swarm) deliberates on the best architecture.
- **Verification**: `Ralph Loop` heals the code before saving.

### 2. Codez-Fix (Debugging)
// turbo
```bash
codez fix path/to/failing_script.py
```
- **Action**: Analyzes the error (if provided) or runs a lint/test check.
- **Healing**: Multi-tier Ralph healing (Minimal -> Standard).

### 3. Codez-Identify (Skill Discovery)
// turbo
```bash
codez skills
```
- **Action**: Lists available domain specialized skills.
- **Usage**: Reference these skills in your generate prompts for better accuracy.

### 4. Codez-Audit (Quality Check)
// turbo
```bash
codez audit "task description" --file="implementation.py"
```
- **Action**: Triggers the `AuditorAgent` for security and standard compliance.

---

## ⚡️ Best Practices
1. **Be Specific**: Include platform and technology in the prompt.
2. **Use Skills**: If you have a `.md` skill file, `codez` will automatically read it.
3. **Loop Mode**: Use `--with-loop=deep` for complex tasks where accuracy is critical.
