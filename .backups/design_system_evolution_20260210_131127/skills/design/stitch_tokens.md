# Skill: Google Stitch Design Tokens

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

3. **Multi-Platform Adaptation**:
    - Stitch tokens should be used to ensure UI consistency between Web, Telegram Mini App, and Mobile views.

4. **Dynamic Scaling**:
    - Use Stitch spacing tokens to ensure responsive layouts without ad-hoc magic numbers.
