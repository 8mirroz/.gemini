# Multi-Agent Orchestration: Kimi & OpenCode

## 🎯 Global Mission
Optimize token usage and enhance design capabilities by offloading specialized tasks to Kimi k2.5 and OpenCode.

## 🤖 Agent Roles

### 1. Kimi k2.5 Agent (The Aesthetic Lead)
- **Model**: `kimi-k2.5`
- **Focus**: UI components, CSS/Styling, Visual design logic, Long-context documentation research.
- **Workflow**: 
  - Uses `kimi term` for interactive design sessions.
  - Provies high-fidelity React/Tailwind components.
  - Handled via `kimi-cli`.

### 2. OpenCode Agent (The Multi-Agent Coder)
- **Model**: `opencode-agent`
- **Focus**: Logic implementation, multi-step code generation, local script execution.
- **Workflow**:
  - Uses `kimi term` or OpenCode CLI (`opencode agent start`).
  - Supports `Swarm Mode` (up to 100 agents) for complex decompositions.
  - Backup: Gemini 3 Flash -> Claude Sonnet 4.7.

## ⚙️ Integration Schema

### Orchestrator Switch (Model Router)
| Task Type | Preferred Tool | Fallback |
|-----------|----------------|----------|
| UI / Styling | Kimi k2.5 | Gemini 3 Flash / Sonnet 4.7 |
| Complex Logic | OpenCode (Agent) | o4-mini / GPT-5.3 |
| Research | Perplexity Sonar Pro | Kimi k2.5 (Thinking) |
| Architecture | o3 (Codex) | Kimi k2.5 (Swarm) |

## 🛠️ Commands
- `codez gen --mode=designer "..."` -> Routes to Kimi.
- `codez gen --mode=agentic "..."` -> Routes to OpenCode.
