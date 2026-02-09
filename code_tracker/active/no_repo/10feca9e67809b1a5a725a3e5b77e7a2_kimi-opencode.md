�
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
  - Uses `opencode` CLI with specialized agents (`--agent`).
  - Optimized for token efficiency in iterative development.

## ⚙️ Integration Schema

### Orchestrator Switch (Model Router)
| Task Type | Preferred Tool | Fallback |
|-----------|----------------|----------|
| UI / Styling | Kimi k2.5 | Gemini 2.0 Flash |
| Complex Logic | OpenCode | Gemini 2.0 Pro |
| Research | Perplexity | Kimi k2.5 |
| Self-Healing | Ralph Loop | OpenCode |

## 🛠️ Commands
- `codex gen --mode=designer "..."` -> Routes to Kimi.
- `codex gen --mode=agentic "..."` -> Routes to OpenCode.
�
*cascade0821file:///Users/user/.gemini/rules/kimi-opencode.md