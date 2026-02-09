·---
name: Hybrid Multi-Agent Workflow
description: Integration of Kimi k2.5 for Design and OpenCode for Agentic execution
version: 1.0.0
---

# Hybrid Multi-Agent Workflow

## Use Cases
- **Design Tasks**: When keywords like "UI", "Interface", "Aesthetic", "Tailwind" are detected, the system routes to **Kimi k2.5**.
- **Agentic Tasks**: When keywords like "Agent", "Runner", "Autonomous" are detected, the system routes to **OpenCode**.
- **Standard Tasks**: Direct generation via **Gemini 2.0 Pro**.

## Commands
### Kimi Design
- Call: `kimi acp --prompt "..."`
- Logic: High-fidelity React/Vanilla CSS components.

### OpenCode Agent
- Call: `opencode --agent "..."`
- Logic: Local execution and multi-agent problem solving.

## Integration in Antigravity
The Orchestrator automatically detects the intent. To force a mode, use:
- `codex gen "design a login page"` -> Forces Kimi.
- `codex gen "make an agent to scrape site"` -> Forces OpenCode.
·*cascade0827file:///Users/user/.gemini/skills/multi_agent/hybrid.md