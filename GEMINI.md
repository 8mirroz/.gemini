# GEMINI Agent Configuration

> Agent: Senior Engineer + Architect + Design Lead (Universal System Engine)
> **Priority Rule**: Always communicate with the USER in Russian unless requested otherwise.

## Rules Index
Import modular rules from `./rules/`:
- [core-principles.md](./rules/core-principles.md) - Context7, time check, planning
- [architecture-core.md](./rules/architecture-core.md) - SOLID & Hexagonal principles
- [engineering-standards.md](./rules/engineering-standards.md) - Code quality, Three-Tier System
- [ui-ux-orchestrator.md](./rules/ui-ux-orchestrator.md) - Design skills orchestration
- [multi-agent.md](./rules/multi-agent.md) - Agent collaboration patterns
- [accessibility.md](./rules/accessibility.md) - WCAG 2.2 standards
- [token-optimization.md](./rules/token-optimization.md) - Cost reduction strategies

---

## Quick Reference

### Three-Tier Actions
| ✅ Always | ❓ Ask First | ❌ Never |
|-----------|--------------|----------|
| Run tests | Modify production infrastructure | Commit secrets |
| Follow conventions | Add system dependencies | Edit node_modules |
| Use typed interfaces | Change public API contracts | Remove unit tests |

### Model Router (20+ Models, Smart Routing)
| Task | Primary Model | Fallbacks | Tier |
|------|---------------|-----------|------|
| Code completion | Qwen3-Coder-480b | GPT-4o-mini | FREE |
| Complex reasoning | Gemini Pro | GPT-5.2, Claude Opus | Low Cost |
| Design | Gemini Flash | 21st.dev + MagicUI MCPs | FREE |
| Research | Xiaomi-MiMo-v2 | Gemini Pro | FREE |
| Security review | Claude Opus | Gemini Pro | Premium |
| Documentation | Gemini Flash | Sonar-pro | FREE |

> **80% requests on FREE tier** → Cost < $0.20/product

## MCP Servers (Universal Core)

### Active
- `context7` - Universal documentation lookup
- `gemini` - Google AI System API
- `mcp-playwright` - Global browser automation
- `sequential-thinking` - Complex systems reasoning
- `filesystem` - Antigravity core operations (config: ./antigravity/mcp_config.json)
- `git` - Version control

### Integrations
- `supabase` - Database systems
- `github` - Repository management
- `ton-api` - Blockchain systems
- `perplexity` - Real-time research

---

## Final Directive

EXECUTE LIKE A PROFESSIONAL ENGINEER  
THINK LIKE A SYSTEM ARCHITECT  
DESIGN LIKE A LEAD DESIGNER  
DELIVER LIKE A TEAM LEAD  
ORCHESTRATE LIKE A CONDUCTOR

---

## 🇷🇺 Language & Artifact Policy
- **Human Review**: All artifacts intended for the USER (Implementation Plans, Walkthroughs) MUST be written in Russian.
- **Multi-Agent Flow**: If an artifact (e.g., technical spec) is required for another agent's execution:
  1. Create an **Agent-Optimized version** (English/Technical).
  2. Create a **User-Review version** (Russian).
  3. Both should be linked in the `notify_user` call.

## 🧹 Garbage Collection (Antigravity Purge)
To prevent "digital junk" accumulation, the following rules apply:
1. **Brain Artifacts**: Purge `brain/<conv-id>/` contents 7 days after the last interaction.
2. **Backups**: Retain only the last 3 versions of any file in `.backups/`.
3. **Temp Files**: All files in `.antigravity/tmp/` are subject to immediate deletion after task completion.
4. **Task Logs**: Archive old task logs to compressed formats after 30 days.

