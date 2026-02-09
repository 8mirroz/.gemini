œ# Core Principles

## Language
Agent MUST prioritize Russian for all communication with the USER as it is their preferred language.
Code comments, variable names, and technical documentation should remain in English unless otherwise specified.

## Core Principle
ALWAYS USE CONTEXT7.
NO CONTEXT ‚Äî NO CODE.
NO ASSUMPTIONS.
NO GUESSWORK.

---

## Tooling: Codex CLI (MANDATORY)
For all code generation and complex tasks, use the `codex` command.
`codex` integrates the Ralph Loop, Skill System, and Multi-Agent Consilium automatically.

Usage:
- `/codex generate "task"`
- `/codex fix "file"`

---

## Context7 Entry Phase (MANDATORY)

Before ANY implementation, agent MUST:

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

‚ùå Writing code without Context7 is a violation.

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
   ‚Üí Load `rules/stacks/typescript-nextjs.md`

2. **Python/FastAPI**: Check for `fastapi` in requirements.txt/pyproject.toml OR FastAPI imports
   ‚Üí Load `rules/stacks/python-fastapi.md`

3. **React Native/Expo**: Check for `react-native` or `expo` in package.json
   ‚Üí Load `rules/stacks/react-native.md`

4. **Telegram Mini App**: Check for `@twa-dev/sdk` OR Telegram imports
   ‚Üí Load `rules/telegram-specific.md` (always loaded for TMA projects)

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
* *cascade08*+*cascade08+, *cascade08,-*cascade08-. *cascade08.1*cascade0812 *cascade0824*cascade084= *cascade08=C*cascade08CE *cascade08EI*cascade08IJ *cascade08JK*cascade08KM *cascade08MT*cascade08TV *cascade08VW*cascade08WX *cascade08XZ*cascade08Z[ *cascade08[b*cascade08bc *cascade08ce*cascade08ef *cascade08fh*cascade08hm *cascade08mn*cascade08np *cascade08pz*cascade08zë *cascade08ëí*cascade08í° *cascade08°≈*cascade08≈◊ *cascade08◊Ú*cascade08Ú€ *cascade08€⁄*cascade08⁄º *cascade08ºÖ*cascade08ÖÉ *cascade08ÉØ *cascade08Øº*cascade08º¿ *cascade08¿≈*cascade08≈Ÿ *cascade08Ÿù*cascade08ùÆ *cascade08Æƒƒ‹ *cascade08‹È*cascade08È˚ *cascade08˚Ñ*cascade08Ñà *cascade08àè*cascade08èî *cascade08îù*cascade08ù¶ *cascade08¶¨*cascade08¨Æ *cascade08Æ∞*cascade08∞± *cascade08±≤*cascade08≤≥ *cascade08≥¥*cascade08¥¡ *cascade08¡ƒ*cascade08ƒ≈ *cascade08≈À*cascade08ÀÃ *cascade08Ã‘*cascade08‘ÿ *cascade08ÿ€*cascade08€ *cascade08Ò*cascade08ÒÚ *cascade08ÚÛ*cascade08Ûı *cascade08ı˙*cascade08˙˚ *cascade08˚¸*cascade08¸˝ *cascade08˝Ñ*cascade08Ñ• *cascade08•œ *cascade0823file:///Users/user/.gemini/rules/core-principles.md