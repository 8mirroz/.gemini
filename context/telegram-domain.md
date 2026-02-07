# Telegram Domain Terminology

## Telegram Mini Apps (TMA)

### Core Concepts

**TMA (Telegram Mini App)**  
Web application that runs inside Telegram messenger. Uses WebApp SDK for native integration.

**WebApp SDK**  
JavaScript library provided by Telegram for Mini App development. Accessed via `window.Telegram.WebApp`.

**initData**  
Encrypted user data passed from Telegram to the Mini App. Contains user ID, username, auth timestamp, and HMAC signature. **MUST be validated on server.**

**initDataUnsafe**  
Parsed version of initData available in the WebApp object. Never trust this data without server-side validation.

---

## UI Components

**MainButton**  
Native Telegram button displayed at the bottom of the Mini App. Used for primary actions (e.g., "Checkout", "Submit").

```typescript
window.Telegram.WebApp.MainButton.setText('Buy Now');
window.Telegram.WebApp.MainButton.show();
```

**BackButton**  
Native back button in the top-left corner. Automatically handles navigation.

**HapticFeedback**  
Vibration feedback for user interactions. Types: `impact`, `notification`, `selection`.

```typescript
window.Telegram.WebApp.HapticFeedback.notificationOccurred('success');
```

**ThemeParams**  
Telegram's current theme colors. Available as CSS variables:
- `--tg-theme-bg-color`
- `--tg-theme-text-color`
- `--tg-theme-button-color`
- `--tg-theme-hint-color`

---

## Payment Methods

**Telegram Stars**  
Internal Telegram currency for digital goods and services. Symbol: ⭐

**Currency Code:** `XTR`  
**Use Case:** Digital products, subscriptions, premium features

**TON (The Open Network)**  
Blockchain platform integrated with Telegram. Native cryptocurrency: Toncoin.

**TON Connect**  
Protocol for connecting TON wallets to Mini Apps. Enables cryptocurrency payments.

**Bot Payments API**  
Telegram's payment system for physical goods. Supports traditional payment providers.

---

## Bot Development (aiogram)

**Router**  
Modular handler container in aiogram. Groups related message/callback handlers.

```python
from aiogram import Router
router = Router()
```

**FSM (Finite State Machine)**  
Pattern for managing conversation context. Tracks user's current state in a multi-step dialog.

**Middleware**  
Global interceptor for all updates. Used for logging, authentication, rate limiting.

**Filter**  
Condition for routing updates to specific handlers. Examples: `F.text == "/start"`, `F.photo`.

**Callback Query**  
Response to inline keyboard button press. Contains `data` field with custom payload.

**Inline Keyboard**  
Buttons attached to messages. Each button can trigger a callback or open a URL.

**Reply Keyboard**  
Custom keyboard that replaces the standard keyboard. Buttons send text messages.

---

## E-commerce Specific

**Product Catalog**  
List of available products with filtering, search, and pagination.

**Cart**  
Temporary storage for selected products before checkout. Persisted in `localStorage` and synced with backend.

**Checkout Flow**  
Multi-step process: Cart Review → Address → Payment → Confirmation.

**Order**  
Confirmed purchase with payment status, delivery address, and item list.

**Invoice**  
Payment request sent via Telegram Bot API. Contains price, description, and payment provider.

---

## Technical Terms

**HMAC-SHA256**  
Cryptographic signature algorithm used to validate `initData`. Prevents tampering.

**Validation Flow:**
1. Extract `hash` from initData
2. Compute HMAC-SHA256 of remaining data using bot token
3. Compare computed hash with provided hash

**ngrok**  
Tool for creating HTTPS tunnels to localhost. Required for local TMA development (Telegram requires HTTPS).

**@BotFather**  
Official Telegram bot for creating and managing bots. Use `/newapp` command to register Mini App URL.

**WebView**  
Embedded browser component inside Telegram that renders Mini Apps.

**Safe Area**  
Screen region that's not obscured by system UI (notches, home indicators). Use `viewport-fit=cover` meta tag.

---

## Performance Metrics

**API Latency**  
Time between request and response. Target: **< 100ms** (from NotebookLM).

**UI Load Time**  
Time from app launch to first interactive state. Target: **< 2 seconds**.

**Frame Rate**  
Animation smoothness. Target: **60 FPS**.

**Bundle Size**  
Total size of JavaScript/CSS files. Target: **< 500KB gzipped**.

---

## CIS Market Specifics

**CIS (Commonwealth of Independent States)**  
Post-Soviet countries: Russia, Kazakhstan, Belarus, Ukraine, etc.

**RUB (Russian Ruble)**  
Primary currency for Russian market. Symbol: ₽

**Payment Terms**  
B2B standard: 14-30 days deferred payment ("отсрочка платежа").

**Popular Platforms**  
- **Avito:** Largest classifieds platform
- **Wildberries:** E-commerce marketplace
- **Ozon:** Amazon-like marketplace

---

## Common Abbreviations

- **TMA:** Telegram Mini App
- **TON:** The Open Network
- **FSM:** Finite State Machine
- **API:** Application Programming Interface
- **SDK:** Software Development Kit
- **JWT:** JSON Web Token
- **CORS:** Cross-Origin Resource Sharing
- **ORM:** Object-Relational Mapping
- **CDN:** Content Delivery Network

---

## References

- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Telegram WebApp SDK](https://core.telegram.org/bots/webapps)
- [TON Documentation](https://docs.ton.org/)
- [aiogram Documentation](https://docs.aiogram.dev/)
