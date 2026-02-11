# Code Generation Factory (Labs Protocol)

## 🏭 Overview
This protocol defines how to delegate complex code generation tasks to **Perplexity "Create" (Labs)** to optimize token usage and leverage specialized code-generation models.

## 🛠 Delegation Criteria
**Delegation to Factory (Perplexity) is REQUIRED when:**
1. **New UI Components**: Creating complex React/Tailwind components from scratch.
2. **Boilerplate Generation**: Setting up new modules, API structures, or database schemas.
3. **Complex Logic**: Tasks involving heavy algorithmic thinking where the main agent context is already cluttered.
4. **Token Preservation**: Long-running generation tasks that would exceed the main orchestrator's output limits or context window.

## 🤖 Multi-Agent Workflow
1. **Orchestrator (Antigravity)**: Defines the requirements, dependencies, and styles (e.g., "React 19, Tailwind 4, Glassmorphism").
2. **Factory (Perplexity MCP)**: Generates the code based on the strict requirements.
3. **QA Agent (Local)**: Validates the generated code for lint errors and local compatibility.
4. **Integration**: Orchestrator places the code in the final file structure.

## 📉 Token Optimization
- Instead of the main model generating 500 lines of CSS/React, it sends a **10-line request** to Perplexity.
- Results are piped directly into files, minimizing the "chat" overhead.

## 🛡 Quality Control
- Every Factory output must pass a **Local Lint Check**.
- Orchestrator must verify that Factory output follows the [Engineering Standards](./engineering-standards.md).
