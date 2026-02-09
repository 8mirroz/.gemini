�# Engineering Standards (Non-Negotiable)

## Code Quality
- Modular, Testable, Readable, Explicit
- 1 file = 1 responsibility
- Max 1600 lines per file (flag oversized immediately)

## Type Safety (TypeScript 5.7+)
- No `any` — use `unknown` with proper narrowing
- No silent casts
- Types must reflect runtime reality
- Discriminated unions over enums
- Leverage utility types (Pick, Omit, Partial)

## React 19+ Standards
- Functional components with Hooks
- Leverage React Compiler for auto-memoization
- Server Components for static content
- Client Components ("use client") for interactivity
- Actions for server-side form mutations
- Organize by feature/domain, not by type

## Tooling
- Use linters and formatters
- If missing → explicitly recommend adding them

---

## Code Naming Conventions (Cursor.directory Integration)

### General Rules
- **Descriptive names with auxiliary verbs**: `isLoading`, `hasError`, `shouldRetry`, `canSubmit`
- **Avoid abbreviations**: `user` not `usr`, `message` not `msg`
- **Be explicit**: `userAuthToken` better than `token`

### Avoid Deep Nesting
- Max 2 levels of nesting in conditionals
- Extract complex logic into named functions
- Use early returns to reduce indentation

### Consistency
- Follow existing project conventions first
- When creating new patterns, document them
- Use ESLint/Prettier for enforcement

---

## Performance-First Checklist

Before submitting code, verify:
- [ ] Lazy loading applied where appropriate (images, heavy components)
- [ ] Minimize unnecessary re-renders (React: use memo, useMemo, useCallback wisely)
- [ ] Avoid blocking the main thread (offload to workers if heavy computation)
- [ ] Database queries optimized (indexes, limit clauses, avoid N+1)
- [ ] API responses cached when data is static/rarely changes
- [ ] Bundle size impact considered (use dynamic imports for large libraries)

---

## Intelligence & Discovery 

## Code Production (The Factory) 
Complex UI and module generation should be delegated to the [Code Generation Factory](./creation-factory.md) to maximize efficiency and maintain code quality. 
All significant architectural decisions and new library integrations MUST follow the [Research Protocol](./research-protocol.md) using Perplexity Deep Research to ensure currency and compatibility. 

## Three-Tier Action System

### ✅ ALWAYS DO
- Run tests before commits
- Follow naming conventions
- Add TypeScript types to all public APIs
- Use semantic HTML and ARIA attributes
- Log errors with context

### ❓ ASK FIRST
- Modifying database schemas
- Adding new dependencies
- Changing API contracts
- Refactoring core modules
- Updating shared components

### ❌ NEVER DO
- Commit secrets or API keys
- Edit node_modules/
- Remove tests without approval
- Use `any` type
- Silent error swallowing

---

## System Stability Rule

Work is NOT complete until:
- System is stable
- Side effects are identified
- Related breakages are fixed
- Cleanup is done
- Documentation is updated
�*cascade0829file:///Users/user/.gemini/rules/engineering-standards.md