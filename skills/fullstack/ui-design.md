---
name: UI Design (Fullstack)
description: Premium UI patterns for web and Telegram Mini Apps
---

# UI Design Skill

## Overview
Design guidelines for creating premium, state-of-the-art interfaces.

## Key Principles
1. **Theme Sync:** Use CSS variables (Telegram: `var(--tg-theme-...)`)
2. **Mobile First:** Design for touch screens and safe areas
3. **Haptic Feedback:** Use for all interactive elements
4. **Performance:** Lazy load images, optimize LCP

## Premium Design Presets

### 💎 Glassmorphism
```css
.glass-effect {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 16px;
}
```

### 🎨 Color Palettes (HSL)
- **Primary:** `hsl(210, 100%, 50%)` (Deep Azure)
- **Accent:** `hsl(340, 100%, 60%)` (Vibrant Rose)
- **Dark BG:** `hsl(220, 20%, 10%)`

### ✨ Micro-Animations
```css
.hover-lift {
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.hover-lift:hover {
  transform: translateY(-4px);
}
```

## Design Sources (Priority Order)
1. **Stitch** (Google) - Primary for design tokens
2. **21st.dev** - Community components (MCP: magic-21st)
3. **MagicUI** - Animated components (MCP: magic-ui)
4. **Pinterest** - Visual inspiration

## Resources
- [Telegram WebApp Theme Params](https://core.telegram.org/bots/webapps#themeparams)
- [Material Design 3](https://m3.material.io/)
