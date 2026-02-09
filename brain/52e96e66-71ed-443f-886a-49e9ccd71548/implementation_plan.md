# Universal Antigravity System Refactoring

This plan outlines the steps to decouple Antigravity from specific project paths and folders, transforming it into a universal, system-wide agentic development engine.

## User Review Required

> [!IMPORTANT]
> This refactoring will remove access to specific folders like `Antigravity/PRJ` and `TGapp` from the default workspace and MCP filesystem server. All future work will be performed relative to the system's core or explicitly provided paths.

## Proposed Changes

### [Component] Configuration Cleanup

#### [MODIFY] [mcp-servers.json](file:///Users/user/.gemini/mcp-servers.json)
- Remove hardcoded paths to `/Volumes/Macintosh HD - Data/IDE/Windsurf`.
- Update `filesystem` server to only mount `/Users/user/.gemini` by default.
- Generalize server descriptions to remove project-specific references (e.g., "TG e-com backend").

#### [DELETE] [PRJ.code-workspace](file:///Users/user/.gemini/PRJ.code-workspace)
- Remove the multi-root workspace file to eliminate project-level scoping.

### [Component] Global Rules & Skills

#### [MODIFY] [GEMINI.md](file:///Users/user/.gemini/GEMINI.md)
- Update the "Agent" definition to emphasize universal system architecture.
- Remove project-specific paths from the "Rules Index".

#### [MODIFY] [core-principles.md](file:///Users/user/.gemini/rules/core-principles.md) (if it exists)
- Ensure all principles are platform-agnostic.

#### [MODIFY] [libraries.md](file:///Users/user/.gemini/antigravity/toolkit/utils/design/libraries.md)
- Ensure the registry is presented as a universal resource, not tied to a specific project.

### [Component] Skills Refinement

#### [MODIFY] [visual_intelligence.md](file:///Users/user/.gemini/skills/design/visual_intelligence.md)
- Ensure all references to "TG Mini Apps" or specific UI frameworks are treated as examples, not hard dependencies.

---

## Verification Plan

### Automated Tests
- None, as this is a configuration refactor.

### Manual Verification
1. **Tool Check**: Verify that `filesystem` tool no longer shows project folders outside `.gemini`.
2. **Path Verification**: Run `find` or `ls` via agent to confirm no project-specific paths are referenced in active config files.
3. **Skill Check**: Invoke "Design Acceleration" workflow to ensure it still functions without project-specific context.
