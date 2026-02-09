# Implementation Plan - Neo Swarm Workflow & System Upgrade

Create the "Neo" master orchestrator and upgrade the system architecture to support a global range of product types (VR, Games, Blockchain, Hardware, etc.).

## Proposed Changes

### [Master Workflow]
#### [NEW] [neo.md](file:///.agent/workflows/neo.md)
- Define the `Neo` workflow as the ultimate task orchestrator.
- High-level logic: 
    1. **Neo-Analyze**: Swarm analysis using `gpt-5.2` to determine platform requirements.
    2. **Neo-Research**: Deep dive using Perplexity `sonar-pro` with 2026 data.
    3. **Neo-Design**: Platform-agnostic design system generation.
    4. **Neo-Swarm**: Simultaneous multi-agent generation (Consilium Mode).
    5. **Neo-Audit**: Jules expert security scan + Auditor agent critic.
    6. **Neo-Deploy**: Automatic release via Render/Vercel or platform-specific builds.

### [Orchestrator Enhancements]
#### [MODIFY] [orchestrator.py](file:///Users/user/.gemini/antigravity/toolkit/agents/orchestrator.py)
- Update code generation prompts to incorporate "Platform Context".
- Add logic to branch based on product type (e.g., use specialized prompts for Godot/Unreal vs Web).
- Integrate the broader list of platforms into the planning phase.

### [Design System]
#### [MODIFY] [design-system.md](file:///.agent/workflows/design-system.md)
- Update the workflow to handle non-web platforms.
- Add "Figma-to-Code" and "Platform-Specific Tokens" (e.g., Unreal UI, Hardware LCD themes).

## Verification Plan

### Automated Tests
- Run `tests/test_neo_orchestration.py` (to be created) to verify that the Neo workflow correctly branches into different platform logics.
```bash
python3 -m pytest tests/test_neo_orchestration.py
```

### Manual Verification
1. **Trigger Neo**: Run `/neo "Create a basic Godot 4.x player controller with VR support"`.
2. **Verify Output**: Check if the generated code includes Godot-specific GDScript and VR-related nodes/classes.
3. **Verify Audit**: Check if the code passes the Jules audit trail for security/best practices.
