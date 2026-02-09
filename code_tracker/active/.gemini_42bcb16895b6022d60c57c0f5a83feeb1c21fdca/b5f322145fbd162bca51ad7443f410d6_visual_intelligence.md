 # Skill: Design Visual Intelligence

## Context
This skill enables the agent to interpret visual aesthetics, moodboards, and design trends (primarily from Pinterest) and translate them into functional React/CSS code.

## Guidelines
1. **Aesthetic Extraction**: When given a moodboard or Pinterest reference, identify:
    - Dominant color palettes (Primary, Secondary, Accent).
    - Typography styles (Serif vs Sans, Weight, Spacing).
    - Component shapes (Border-radius: sharp, rounded, glassmorphism).
    - Visual effects (Shadows, Gradients, Blurs).

2. **Style translation**:
    - **Premium/Minimal**: Use white space, subtle HSL shadows, and high-quality typography.
    - **Vibrant/Active**: Use bold gradients, micro-animations, and high-contrast elements.
    - **Luxury/Dark**: Use glassmorphism, gold/slate accents, and deep blurred backgrounds.

3. **Stitch Integration**:
    - Map identified visual properties to Stitch design tokens where possible.
    - Use variables like `--ds-color-primary` instead of hardcoded hex values.

4. **Kimi (OpenCode) Guidance**:
    - When delegating to Kimi, include the "Aesthetic DNA" in the prompt to ensure the generated UI follows the visual intelligence.

5. **Library Utilization**:
    - Consult [libraries.md](file:///Users/user/.gemini/antigravity/toolkit/utils/design/libraries.md) for pre-built components.
    - Favor **Magic UI** for high-impact animations and **shadcn/ui** for accessible structures.
    - When generating UI, cross-reference these libraries to avoid reinventing complex components.
¾	*cascade08¾	 *cascade08"(42bcb16895b6022d60c57c0f5a83feeb1c21fdca2?file:///Users/user/.gemini/skills/design/visual_intelligence.md:file:///Users/user/.gemini