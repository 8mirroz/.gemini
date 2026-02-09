ü# Skill: Google Stitch Design Tokens

## Context
Google Stitch provides a standardized way to define and consume design tokens (colors, spacing, typography) across different platforms.

## Implementation Standards
1. **Token Hierarchy**:
    - Use **System Tokens** for global values.
    - Use **Semantic Tokens** for intent-based styling (e.g., `ds-sys-color-surface-container`).
    - Use **Component Tokens** for specific UI elements.

2. **Integration with CSS**:
    - Always prefer CSS variables provided by the Stitch MCP server.
    - If a token is missing, define it in `index.css` following the Stitch naming convention.

3. **Multi-Platform Adapation**:
    - Stitch tokens should be used to ensure UI consistency between Web, Telegram Mini App, and Mobile views.

4. **Dynamic Scaling**:
    - Use Stitch spacing tokens to ensure responsive layouts without ad-hoc magic numbers.
ü*cascade08"(42bcb16895b6022d60c57c0f5a83feeb1c21fdca29file:///Users/user/.gemini/skills/design/stitch_tokens.md:file:///Users/user/.gemini