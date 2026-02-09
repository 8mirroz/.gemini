±---
name: Visual Intelligence
description: Design research from Pinterest and Stitch
---

# Visual Intelligence Skill

## Overview
Leverage visual inspiration from design sources to inform UI decisions.

## Design Sources (Priority)

### 1. Google Stitch (Primary)
```python
# Use Stitch API for design tokens
# Fallback to alternatives at 80% quota
STITCH_API_KEY = os.getenv("STITCH_API_KEY")
```

### 2. Pinterest (Inspiration)
- **Profile:** [https://pin.it/74iZlRbLb](https://pin.it/74iZlRbLb)
- **Purpose:** Visual trends and aesthetics

### 3. 21st.dev (Components)
- MCP: `magic-21st`
- Community-built React components

### 4. MagicUI (Animations)
- MCP: `magic-ui`
- Animated components with Framer Motion

## Core Capabilities
1. **Style Extraction:** Identify design languages (Glassmorphism, Brutalism)
2. **Color Mapping:** HSL-based color tokens from pins
3. **Typography:** Font pairings and hierarchy patterns
4. **Layout:** Card styles, grids, navigation patterns

## Integration with AdaptiveDesignSystem
```python
from design.adaptive_system import AdaptiveDesignSystem

# Uses Stitch â†’ 21st.dev â†’ MagicUI fallback chain
design = AdaptiveDesignSystem()
tokens = await design.get_design_tokens(project_type="e-commerce")
tailwind_config = design.generate_tailwind_config(tokens)
```

## Fallback Logic (80% threshold)
```python
async def get_design_source():
    if stitch_quota_remaining > 0.2:  # More than 20% left
        return StitchSource()
    else:
        return fallback_to_21st_dev()
```

## Config File
`~/.gemini/context/memory/visual/config.json`
±*cascade082Dfile:///Users/user/.gemini/skills/multi-agent/visual-intelligence.md