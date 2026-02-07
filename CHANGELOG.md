# Changelog

All notable changes to the `.gemini/` configuration will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.0] - 2026-02-04

### Added
- **Core Configuration:**
  - `settings.json` with model configs, security, hooks, and telemetry
  - `.gemini-version` for version tracking
  - This `CHANGELOG.md` for change tracking

- **MCP Servers:**
  - `mcp/servers.json` configuration for Google Search, Maps, Telegram Bot MCP, TON API
  - `mcp/schemas/tool-definitions.json` for MCP response validation

- **Rules Enhancement:**
  - `rules/validation-schemas.md` for structured output validation
  - `rules/security-rules.md` for API key management and HMAC validation
  - `rules/telegram-specific.md` for TMA development guidelines
  - `rules/README.md` with rules documentation

- **Workflows:**
  - `.agent/workflows/error-handling.md` with retry strategies and circuit breakers
  - `.agent/workflows/telegram-miniapp-wf.md` for multi-agent e-commerce workflow
  - `.agent/workflows/checkpoints/` directory for state persistence

- **Context Files:**
  - `context/project-context.md` for TG e-com project description
  - `context/code-conventions.md` with TypeScript/Python standards
  - `context/telegram-domain.md` with TMA terminology
  - `context/memory/` for persistent context storage

- **Lifecycle Hooks:**
  - `.agent/hooks/BeforeAgent.js` for pre-execution validation
  - `.agent/hooks/AfterAgent.js` for cleanup and telemetry

- **Skills System:**
  - `ui-design_SKILL.md` for Telegram Mini App UI patterns
  - `telegram-bot_SKILL.md` for aiogram 3.x best practices
  - `payment-integration_SKILL.md` for Telegram Stars and TON integration
  - `e-commerce_SKILL.md` for catalog, cart, and checkout flows

- **Extensions:**
  - `extensions/` directory structure for custom MCP servers
  - `extensions/telegram-bot-mcp/` for Telegram Bot API integration
  - `extensions/avito-parser/` for Russian marketplace integration

- **Telemetry:**
  - `telemetry/telemetry.json` for monitoring API calls and token usage

### Changed
- Updated `GEMINI.md` references to point to new modular structure
- Enhanced `core-principles.md` with date/time check mandate
- Updated `token-optimization.md` to remove DeepSeek references

### Removed
- DeepSeek references from all configuration files (API instability)

## [2.1.0] - 2026-02-03

### Added
- Date check requirement in `core-principles.md`
- Token optimization updates in workflows

### Changed
- Disabled DeepSeek MCP server
- Updated AI Studio integration workflow

### Removed
- DeepSeek from active MCP servers list

## [2.0.0] - 2026-01-15

### Added
- Initial `.gemini/` structure
- AI Studio integration workflow
- Model router configuration
- Core principles and engineering standards
- UI/UX orchestrator rules
