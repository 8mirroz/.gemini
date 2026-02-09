# Deep Configuration Audit & Optimization

This plan addresses configuration fragmentation, establishes best practices, and creates a unified structure for optimal Antigravity performance.

## User Review Required

> [!IMPORTANT]
> **Configuration Consolidation:** I will merge scattered config files into a single source of truth at `/Users/user/.gemini/`. Project-specific overrides will remain in `.agent/` directories.
>
> [!WARNING]
> **MCP Server Deduplication:** Currently, MCP servers are defined in both global (`/Users/user/.gemini/mcp-servers.json`) and project-specific locations. I will consolidate these to avoid conflicts.

## Proposed Changes

### Global Configuration Hub

#### [MODIFY] [mcp-servers.json](file:///Users/user/.gemini/mcp-servers.json)
- Add missing servers from project configs (telegram-bot, ton-api).
- Standardize naming: Use kebab-case for Node servers (`telegram-bot-mcp`).
- Add `enabled` flags for easy toggling.
- Document each server's purpose.

#### [NEW] [.env.schema](file:///Users/user/.gemini/.env.schema)
- Create schema documenting all required API keys.
- Use annotations: `@type`, `@required`, `@sensitive`.

---

### Project-Specific Configuration

#### [MODIFY] [.agent/mcp-servers.json](file:///Volumes/Macintosh HD - Data/IDE/Antigravity/PRJ/.agent/mcp-servers.json)
- Keep only project-specific servers (avito-parser).
- Reference global servers via inheritance pattern.

#### [NEW] [.agent/README.md](file:///Volumes/Macintosh HD - Data/IDE/Antigravity/PRJ/.agent/README.md)
- Document the `.agent/` directory structure.
- Explain rules, skills, and workflows organization.

---

### Rules System Optimization

#### [MODIFY] [rules/core-principles.md](file:///Users/user/.gemini/rules/core-principles.md)
- Sync with project-level rules to avoid duplication.
- Add cross-references to related skills.

#### [DELETE] Duplicate rules in `/Volumes/Macintosh HD - Data/IDE/Antigravity/PRJ/.agent/rules/`
- Remove duplicates of global rules.
- Keep only Telegram-specific rules (`tg-rules01.md`).

---

### Skills System Enhancement

#### [NEW] [skills/README.md](file:///Volumes/Macintosh HD - Data/IDE/Antigravity/PRJ/.agent/skills/README.md)
- Document skill bundles (Essentials, Web Wizard, Agent Architect).
- Create usage examples.

#### [MODIFY] All `*_SKILL.md` files
- Add YAML frontmatter with `name` and `description`.
- Follow naming convention: `skill-name_SKILL.md`.

---

### Error Detection & Fixes

#### TypeScript Configuration
- Verify `tsconfig.json` extends base config properly.
- Check for missing type definitions.

#### Environment Variables
- Audit all `.env` files for missing keys.
- Create `.env.example` templates.

## Verification Plan

### Automated Tests
```bash
# Validate JSON configs
find . -name "*.json" -exec jq empty {} \;

# Check for duplicate MCP servers
grep -r "mcpServers" /Users/user/.gemini /Volumes/Macintosh\ HD\ -\ Data/IDE/Antigravity/PRJ
```

### Manual Verification
- Test MCP server connections after consolidation.
- Verify rules are loaded correctly from global location.
- Confirm skills are accessible in both workspaces.
