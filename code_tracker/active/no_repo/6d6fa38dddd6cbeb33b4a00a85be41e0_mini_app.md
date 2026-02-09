¶---
name: Telegram Mini App Development
description: Expert skill for building high-performance Telegram Mini Apps (TMA) with React & Python.
author: Antigravity
version: 1.0.0
---

# Telegram Mini App Skill

## Core Principles
1. **SDK Initialization**: Always call `window.Telegram.WebApp.ready()` and `expand()`.
2. **User Data**: Access user info via `window.Telegram.WebApp.initDataUnsafe.user`.
3. **Theming**: Use CSS variables like `--tg-theme-bg-color` to stay synchronized with Telegram.
4. **Performance**: Target < 2s load time and 60 FPS animations.

## UI Components
- **MainButton**: Primary CTA for checkout/confirmation.
- **BackButton**: Standard navigation.
- **HapticFeedback**: Success/Error/Selection notifications.

## Best Practices
- Use `localStorage` for cart persistence.
- Validate `initData` on the backend using HMAC-SHA256.
- Implement infinite scroll for catalogs.
- Use Bottom Sheets for details and cart summaries.
¶*cascade0826file:///Users/user/.gemini/skills/telegram/mini_app.md