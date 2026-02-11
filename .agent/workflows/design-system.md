---
description: Adaptive design system generation using Stitch and fallbacks
---

# Design System Workflow

## Purpose
Generate a premium, multi-platform design system with automatic fallback logic.

---

## Steps

// turbo
0. **Pinterest Context Check**:
   - If `~/.gemini/knowledge/pinterest/user_preferences.json` exists → load preferences
   - Extract relevant tokens for `product_type` (e.g., "ecommerce" → Color + Modern boards)
   - Inject into Stitch/21st.dev calls as `style_reference`
1. **Initialize Stitch**: Request design tokens from [Google Stitch](https://stitch.withgoogle.com/) using `product_type` and `style`.
2. **Check Quota**: Monitor Stitch API usage.
   - If quota < 80%: Switch source to **21st.dev** (magic-21st MCP).
3. **Aggregate Inspiration**: Browse [Pinterest](https://pin.it/74iZlRbLb) for visual trends.
4. **Generate Multi-Platform Config**:
   - Extract colors (HSL) and specialized tokens (Bento, Spatial, Neo-Brutalism).
   - Define typography scales and responsive breakpoints.
   - Set radii and shadow effects (Glassmorphism / Claymorphism presets).
   - **New**: Generate Apple Vision Pro (Spatial UI) depth layers and materials.
   - **New**: Generate Blockchain (TON/Wallet) state colors and balance styles.
   - **New**: Generate IoT (Low-res/High-contrast) assets for constrained hardware.
5. **Component Selection**:
   - Fetch animated components from **MagicUI**.
   - Fetch complex layouts (Bento, Hero) from **21st.dev**.
   - Fetch platform-specific assets (VisionOS ornaments, TON icons).
6. **AI Review & Optimization**:
   - Use **Gemini Pro** to critique design tokens and ensure accessibility/aesthetic consistency.

---

## Implementation (Design System API)
```python
from design.adaptive_system import AdaptiveDesignSystem

ds = AdaptiveDesignSystem()
output = await ds.generate(
    product_type="ecommerce_mini_app",
    style="glassmorphism",
    platforms=["web"]
)
```

---

## Models Used
- **Design Logic**: `gemini-2.0-flash`
- **Complex UI Props**: `gpt-5.2`
