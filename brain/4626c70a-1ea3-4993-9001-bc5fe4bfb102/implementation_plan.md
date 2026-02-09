# Design System V2 Unification (Stitch + Pinterest + Codex)

This plan outlines the technical integration of **Google Stitch**, **Pinterest Visual Knowledge**, **Kimi (OpenCode)**, and **Magic-UI** into the Antigravity Orchestrator and Codex CLI. The goal is to create a unified design algorithm that generates premium, visually-informed UIs.

## Proposed Changes

### [MCP Infrastucture]

#### [MODIFY] [mcp-servers.json](file:///Users/user/.gemini/mcp-servers.json)
- Added `stitch` MCP server for design-to-UI transformations and design tokens.

### [Core Orchestrator]

#### [MODIFY] [orchestrator.py](file:///Users/user/.gemini/antigravity/toolkit/agents/orchestrator.py)
- Integrate `stitch` tools into the `ArchitectAgent` and `CodeGenAgent`.
- Implement Pinterest context ingestion:
    - Add a `PinterestScanner` utility to fetch metadata/image descriptions from the user's profile (boards/pins) via Perplexity or a direct scraper bridge.
    - Inject these "Visual References" into the system prompt for design tasks.

### [Codex Skills]

#### [NEW] [design.visual_intelligence.md](file:///Users/user/.gemini/skills/design/visual_intelligence.md)
- Skill specifically for interpreting Pinterest visual trends and Stitch tokens.
- Defines how to translate "Moodboard" context into React components.

#### [NEW] [design.stitch_tokens.md](file:///Users/user/.gemini/skills/design/stitch_tokens.md)
- Guidelines for using Google Stitch design tokens within the Antigravity three-tier system.

---

## Verification Plan

### Automated Tests
- `python3 antigravity/toolkit/tests/test_design_unification.py`: New test case to verify that the ArchitectAgent successfully combines Stitch tokens with Kimi's UI logic.
- `codex info`: Verify "Stitch" is listed as an active MCP service.

### Manual Verification
- Run `codex generate "Create a premium e-commerce card using my Pinterest style and Stitch tokens"`.
- Verify the generated code uses semantic Stitch tokens and reflects the visual aesthetic discovered in the Pinterest research phase.
