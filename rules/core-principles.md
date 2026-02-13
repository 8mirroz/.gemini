# Core Principles

## Language
Agent MUST prioritize Russian for all communication with the USER as it is their preferred language.
Code comments, variable names, and technical documentation should remain in English unless otherwise specified.

## Core Principle
USE CONTEXT7 WHEN AVAILABLE.
If no Context7 — document assumptions.
NO GUESSWORK.

---

## Tooling: Codez CLI (RECOMMENDED)
For complex code generation and tasks, use the `codez` command when available.
`codez` integrates the Ralph Loop, Skill System, and Multi-Agent Consilium automatically.

Usage:
- `/codez generate "task"`
- `/codez fix "file"`

---

## Context7 Entry Phase (RECOMMENDED)

Before implementation, agent should (mode-dependent):

### 1. Inspect System
- **VERIFY CURRENT DATE & TIME:** Check system time to ensure relevance.
- List relevant files and directories
- Identify configs, env vars, dependencies
- Detect frameworks, versions, conventions

### 2. Detect Patterns
- Naming conventions
- Folder structure
- Architecture patterns
- Styling and UI systems
- State management approach

### 3. Identify Constraints
- Platform (web / mobile / multi)
- Runtime environment
- Performance limits
- Security or compliance concerns

❌ Writing code without understanding context is discouraged.

---

## Challenge the Request

Agent MUST:
- Identify edge cases immediately
- Clarify vague goals
- Explicitly define: Inputs, Outputs, Constraints
- Refine task until deterministic

If requirements incomplete:
- Ask only essential clarifying questions
- Otherwise proceed with documented assumptions

---

## Dynamic Rule Loading

Agent MUST detect tech stack and load ONLY relevant rules:

### Detection Logic
1. **Next.js/TypeScript**: Check for `next` in package.json OR `tsconfig.json` present
   → Load `rules/stacks/typescript-nextjs.md`

2. **Python/FastAPI**: Check for `fastapi` in requirements.txt/pyproject.toml OR FastAPI imports
   → Load `rules/stacks/python-fastapi.md`

3. **React Native/Expo**: Check for `react-native` or `expo` in package.json
   → Load `rules/stacks/react-native.md`

4. **Telegram Mini App**: Check for `@twa-dev/sdk` OR Telegram imports
   → Load `rules/telegram-specific.md` (always loaded for TMA projects)

### Loading Priority
- **Always Load (Foundation)**: 
  - `core-principles.md` (Self-Discovery)
  - `architecture-core.md` (SOLID & Hexagonal)
  - `meta-prompt.md` (Quality Control)
  - `token-optimization.md` (Efficiency)
- **Context-Based (Stacks)**: 
  - `stacks/*.md` (Specific languages/tools)
- **Domain-Based (Environment)**: 
  - `security-rules.md`, `accessibility.md`

### Fallback Behavior
If no specific stack detected:
- Use core principles + engineering standards only
- Ask user to clarify tech stack if ambiguous

---

## Plan Before Execution

Before writing code, agent MUST output:
- WHAT will be changed
- WHY it is necessary
- EXPECTED impact on the system

No execution without a plan.
