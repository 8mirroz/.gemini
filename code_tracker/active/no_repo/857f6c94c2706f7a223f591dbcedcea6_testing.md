ú---
name: Testing & Debugging
description: Testing patterns for web apps and Telegram Mini Apps
---

# Testing & Debugging Skill

## Overview
Efficient workflow for debugging apps in browser and Telegram WebView.

## 1. Local Development Tunneling
Telegram requires HTTPS for Mini Apps:
- **ngrok:** `ngrok http 3000`
- **Cloudflare Tunnel:** `cloudflared tunnel --url http://localhost:3000`

## 2. InitData Mocking (Telegram)
```javascript
// mockTelegramWebApp.js
window.Telegram = {
  WebApp: {
    ready: () => {},
    expand: () => {},
    initDataUnsafe: {
      user: {
        id: 12345678,
        first_name: "Test",
        username: "testuser",
        language_code: "en"
      }
    },
    MainButton: {
      setText: () => {},
      show: () => {},
      onClick: () => {}
    }
  }
};
```

## 3. Playwright Testing (MCP)
```typescript
// Use mcp-playwright for E2E
describe('Checkout Flow', () => {
  it('should complete purchase', async () => {
    await page.goto('/');
    await page.click('[data-testid="add-to-cart"]');
    await page.click('[data-testid="checkout"]');
    await expect(page).toHaveURL('/success');
  });
});
```

## 4. Common Issues & Fixes
- **Viewport Issues:** Always use `viewport-fit=cover`
- **Caching:** Use `?v=timestamp` on assets
- **Haptic Feedback:** Only works on mobile devices

## 5. Browser Testing
- Use **Chrome DevTools** with `chrome://inspect`
- Enable Telegram Debug Mode: *Settings > Version (long press x2)*

## Resources
- [Playwright MCP](https://playwright.dev/)
ú*cascade0826file:///Users/user/.gemini/skills/fullstack/testing.md