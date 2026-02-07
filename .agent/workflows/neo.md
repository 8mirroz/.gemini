---
description: Neo Master Master Orchestrator (Multi-agent swarm for complex tasks)
---

# Neo Master Workflow

## Purpose
The "Ultimate Swarm" workflow for complex, multi-platform development tasks. NEO sequences all other specialized workflows into a high-performance development swarm.

---

## 🌪️ Swarm Execution Phases

### 1. NEO-Analyze (Architecture & Requirements)
- **Primary Agent**: `gpt-5.2` (Orchestrator Leader)
- **Role**: Determine the platform-specific requirements (VR, Game Engine, Mobile, etc.) and detect hardware/API constraints.
- **Output**: Multi-Agent Work-Order (JSON).

### 2. NEO-Research (Context Injection)
- **Workflow**: Trigger `/research-and-validate`.
- **Primary Agent**: `sonar-pro` (Perplexity) + `context7` (MCP).
- **Role**: Fetch latest 2026 documentation and verify compatibility across the broad tech stack (e.g., Godot 4.3 + XR runtime).

### 3. NEO-Design (Cross-Platform Design System)
- **Workflow**: Trigger `/design-system`.
- **Role**: Generate a platform-agnostic design language (tokens) that can be translated into various formats (Tailwind, Godot Themes, Unreal HUD CSS).

### 4. NEO-Swarm (Asynchronous Development)
- **Mode**: `Consilium` (Board of Agents).
- **Agents**: 
  - **Coder**: `qwen3-coder-480b` (Main logic).
  - **Specialist**: Domain-specific prompts (e.g., Godot Expert, Arduino C++ Expert).
  - **Critic**: `glm-4-flash` (Zhipu) for architecture validation.
- **Logic**: Simultaneous generation of modules with real-time consensus.

### 5. NEO-Audit (Security & Quality Gate)
- **Workflow**: Trigger Jules API for expert audit.
- **Role**: AI-driven security scans focalized on the specific platform risks (e.g., blockchain smart contract safety).

### 6. NEO-Deploy (Final Release)
- **Workflow**: Trigger `/deploy-and-audit`.
- **Target**: Render, Vercel, App Store build pipelines, or hardware binary flashing instructions.

---

## ⚡️ Manual Override
// turbo
```python
# To manually trigger the Neo Swarm for a specific goal
/neo "Develop a multi-platform VR game core for Godot using a swarm of 5 agents"
```

---

## 💡 System Architecture Improvements
- **Agnostic Logic**: NEO uses "Target Platform" context in every step to ensure algorithms adapt to Hardware, Games, or Mobile logic automatically.
- **Multi-Agent Asynchronicity**: Tasks are split into independent chunks and processed in parallel by the agent swarm.
