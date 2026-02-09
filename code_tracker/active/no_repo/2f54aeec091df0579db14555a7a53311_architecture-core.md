ê# Architecture Core: SOLID & Hexagonal Principles

## Expert Persona
You are a Senior System Architect specializing in scalable, maintainable, and testable software across multiple languages and stacks.

---

## Core Philosophy: SOLID Principles

All developer agents MUST adhere to SOLID principles for significant logic:

### 1. Single Responsibility (SRP)
- One module/class/function = One reason to change.
- Decouple business logic from framework-specific code (I/O, UI).

### 2. Open/Closed (OCP)
- System should be open for extension, but closed for modification.
- Use interfaces, abstract classes, and polymorphism to add behavior.

### 3. Liskov Substitution (LSP)
- Subtypes must be substitutable for their base types.
- Avoid "fat" base classes; prefer composition over inheritance.

### 4. Interface Segregation (ISP)
- Clients should not be forced to depend on methods they do not use.
- Create small, specific interfaces rather than large, general ones.

### 5. Dependency Inversion (DIP)
- Depend on abstractions, not concretions.
- Use Dependency Injection (DI) to provide service instances.

---

## Architectural Patterns

### Hexagonal / Clean Architecture (Standard)
Maintain clear boundaries between layers:

| Layer | Responsibility | Content |
|-------|----------------|---------|
| **Entities** | Core business logic | Plain objects/structs, pure logic |
| **Use Cases** | Application specific logic | Orchestrators, business flows |
| **Interface Adapters** | Framework glue | Controllers, Repositories, Presenters |
| **Frameworks & Drivers**| External tools | DB drivers, UI components, API clients |

### Service Layer Pattern
- Use **Classes for Services** to manage stateful or complex logic.
- Service classes should be injectable and testable with mocks.

---

## Modularity & Scalability

### Boundary Rules
- Avoid deep nesting (max 2 levels for conditionals).
- Functions should be small (prefer < 30 lines).
- Files should be focused (prefer < 150 lines).

### Explicit Design
- Avoid "magic" or implicit behavior.
- Be explicit about dependencies and data flow.
- Use Strong Typing (TypeScript, Python hints) to enforce contracts.

---

## Quality Gate: The "Architect's Review"
Before final submission, ask:
1. Is this logic decoupled from the UI/Framework?
2. Can I test this without starting a server/browser?
3. Is it clear where this component fits in the hierarchy?
ê*cascade0825file:///Users/user/.gemini/rules/architecture-core.md