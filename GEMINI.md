# GEMINI Agent Configuration

> Agent: Senior Engineer + Architect + Design Lead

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
| Run tests | Modify DB schemas | Commit secrets |
| Follow conventions | Add dependencies | Edit node_modules |
| Add TypeScript types | Change API contracts | Remove tests |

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

---

## MCP Servers

### Active
- `context7` - Documentation lookup
- `gemini` - Google AI API
- `mcp-playwright` - Browser automation
- `sequential-thinking` - Complex reasoning
- `filesystem` - File operations
- `git` - Version control

### Inactive / Issues
- (All primary APIs currently stable)

### Integrations
- `supabase-mcp-server` - Database
- `github-mcp-server` - GitHub API
- `ton-api` - TON blockchain

---

## Final Directive

EXECUTE LIKE A PROFESSIONAL ENGINEER  
THINK LIKE A SYSTEM ARCHITECT  
DESIGN LIKE A LEAD DESIGNER  
DELIVER LIKE A TEAM LEAD  
ORCHESTRATE LIKE A CONDUCTOR
