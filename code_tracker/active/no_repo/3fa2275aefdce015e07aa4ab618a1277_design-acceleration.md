Ä
---
description: Accelerated workflow for design development using premium UI libraries and Stitch tokens.
---

# Design Acceleration Workflow

This workflow automates the process of creating premium UI components by leveraging existing libraries and adapting them to the Antigravity design system.

## Steps

1. **Aesthetic Extraction**:
   - Use `visual_intelligence.md` to analyze design references (Pinterest, screenshot, or description).
   - Identify "Aesthetic DNA": Colors, Typography, Shapes, Effects.

2. **Library & Component Selection**:
   - Reference `libraries.md` to find the best match for the required components.
   - Priority: 
     - **Magic UI** for animations/landing blocks.
     - **shadcn/ui** for standard interactive elements.
     - **Preline/Float UI** for specialized sections (pricing, features).

3. **Stitch Token Adaptation**:
   - Map the selected component's raw Tailwind/CSS values to **Stitch Tokens**.
   - Ensure the use of semantic variables like `--ds-sys-color-primary`.

4. **Code Assembly**:
   - Generate the React/Tailwind code.
   - Ensure responsive layout, accessibility (WCAG), and dark mode support.
   - Add micro-animations where appropriate.

5. **Verification**:
   - Verify the component against the original "Aesthetic DNA".
   - (Optional) Run browser tests to ensure visual correctness.
Ä
*cascade082:file:///Users/user/.agent/workflows/design-acceleration.md