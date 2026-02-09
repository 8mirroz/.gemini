ß---
description: Adaptive design system generation using Stitch and fallbacks
---

# Design System Workflow

## Purpose
Generate a premium, multi-platform design system with automatic fallback logic.

---

## Steps

// turbo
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
Ç *cascade08ÇÉ*cascade08ÉÊ *cascade08ÊË*cascade08ËÌ *cascade08ÌÕ*cascade08Õù *cascade08ù°*cascade08°Ï *cascade08Ïê*cascade08ê *cascade08¬*cascade08¬² *cascade08²³*cascade08³¶ *cascade08¶Í *cascade08Í×*cascade08×Ø *cascade08ØÜ*cascade08ÜÝ *cascade08Ýâ*cascade08âã *cascade08ãç*cascade08çè *cascade08èì*cascade08ìí *cascade08íñ*cascade08ñò *cascade08ò÷*cascade08÷ø *cascade08øü*cascade08üÿ *cascade08ÿ*cascade08‚ *cascade08‚ƒ*cascade08ƒ„ *cascade08„ *cascade08”*cascade08”• *cascade08•›*cascade08›œ *cascade08œ¤*cascade08¤¥ *cascade08¥²*cascade08²³ *cascade08³º*cascade08º¼ *cascade08¼Å*cascade08ÅÆ *cascade08ÆÈ*cascade08ÈÉ *cascade08ÉÐ*cascade08ÐÑ *cascade08ÑÕ*cascade08Õî *cascade08îó*cascade08óú *cascade08úû*cascade08ûü *cascade08üÿ*cascade08ÿ‚ *cascade08‚…*cascade08…† *cascade08†‡*cascade08‡ˆ *cascade08ˆ‰*cascade08‰ *cascade08©*cascade08©« *cascade08«ƒ	 *cascade08ƒ	‹	*cascade08‹	’	 *cascade08’	 	*cascade08 	²	 *cascade08
²	Ú	 Ú	ë	*cascade08
ë	í	 í	ó	*cascade08
ó	 
  
©
*cascade08
©
«
 «
²
*cascade08
²
´
 ´
¾
*cascade08
¾
¿
 ¿
Å
*cascade08
Å
Æ
 Æ
Ë
*cascade08
Ë
Í
 Í
Ò
*cascade08
Ò
Ó
 Ó
Û
*cascade08
Û
Ü
 Ü
ê
*cascade08
ê
ì
 ì
ò
*cascade08
ò
ó
 ó
ú
*cascade08ú
ß *cascade082<file:///Users/user/.gemini/.agent/workflows/design-system.md