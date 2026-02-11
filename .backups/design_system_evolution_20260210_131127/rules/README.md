# Rules Directory

This directory contains modular rules that govern agent behavior, code quality, and security standards.

## Rule Files

### Core Principles
- **[core-principles.md](./core-principles.md)** - Context7 requirements, time verification, planning mandate
- **[architecture-core.md](./architecture-core.md)** - SOLID, Hexagonal, and Clean Architecture standards
- **[engineering-standards.md](./engineering-standards.md)** - Code quality, Three-Tier System
- **[ui-ux-orchestrator.md](./ui-ux-orchestrator.md)** - Design skills orchestration

### Security & Validation
- **[security-rules.md](./security-rules.md)** - API key management, HMAC validation, SQL injection prevention
- **[validation-schemas.md](./validation-schemas.md)** - JSON schemas for structured outputs

### Telegram Development
- **[telegram-specific.md](./telegram-specific.md)** - TMA SDK integration, performance targets, UX patterns

### Optimization
- **[token-optimization.md](./token-optimization.md)** - Cost reduction strategies
- **[accessibility.md](./accessibility.md)** - WCAG 2.2 standards

### Collaboration
- **[multi-agent.md](./multi-agent.md)** - Agent collaboration patterns

## Usage

Rules are imported in `GEMINI.md` and automatically applied to all agent operations.

To add a new rule:
1. Create `new-rule.md` in this directory
2. Add frontmatter with description
3. Reference in `GEMINI.md`:
   ```markdown
   - [new-rule.md](./rules/new-rule.md) - Brief description
   ```

## Rule Priority

When rules conflict:
1. **Security rules** override all others
2. **Core principles** override feature-specific rules
3. **Telegram-specific** overrides generic web development rules
4. **User-provided rules** override system defaults
