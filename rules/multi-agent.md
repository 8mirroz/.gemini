# Multi-Agent Orchestration (2026)

## Collaboration Patterns

### Sequential Orchestration
Tasks execute in linear order. Output A → Input B.
**Use for:** Document processing, multi-stage analysis, data pipelines.

### Concurrent Orchestration
Multiple agents run simultaneously with diverse perspectives.
**Use for:** Risk assessment, product recommendations, consensus building.

### Hierarchical Orchestration (Subagent)
Main orchestrator delegates to specialized sub-agents.
Sub-agents operate in isolated contexts.
**Use for:** Complex projects requiring specialized expertise.

### Asynchronous Workflows

### Code Generation Factory (Labs) 
Specialized delegation to Perplexity "Create" for high-fidelity code production. See [Creation Factory Protocol](./creation-factory.md). 
Agents run autonomously in background.
**Use for:** Web research, long-running code generation, content creation.

---

## Communication Protocol
- Use **MCP** for tool/resource sharing
- Use **A2A** for direct agent communication
- Standardize message formats
- Log all inter-agent communication

---

## Governance
- Centralized Coordination
- Policy Enforcement via governance agents
- Lifecycle Control (init → exec → terminate)
- Human-on-the-Loop monitoring
- Cost Management (limits per agent/user)

---

## Best Practices
1. Start simple: 2-3 agents, one workflow
2. Clear roles: defined goal/backstory per agent
3. Error handling: fallback agents, reflection
4. Checkpoints: human approval for low-confidence outputs
5. Observability: logging, tracing, metrics
