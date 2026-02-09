‘---
name: E-commerce Patterns
description: Catalog, Cart, Checkout flows optimized for web and Mini Apps
---

# E-commerce Skill

## Overview
Standard flows for selling physical and digital goods.

## Components
1. **Catalog:** Infinite scroll, filter by category
2. **Cart:** LocalStorage persistence, sync with backend
3. **Checkout:** Address form, payment method selection

## UX Best Practices
- Show cart count in header/MainButton
- Use haptic feedback on "Add to Cart"
- Validate stock before checkout
- Implement optimistic UI updates

## State Management
```typescript
// Zustand store example
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface CartStore {
  items: CartItem[];
  addItem: (product: Product) => void;
  removeItem: (id: string) => void;
  clearCart: () => void;
}

export const useCart = create<CartStore>()(
  persist(
    (set) => ({
      items: [],
      addItem: (product) => set((state) => ({
        items: [...state.items, { ...product, quantity: 1 }]
      })),
      removeItem: (id) => set((state) => ({
        items: state.items.filter((item) => item.id !== id)
      })),
      clearCart: () => set({ items: [] })
    }),
    { name: 'cart-storage' }
  )
);
```

## Payment Integration
- **Telegram Stars** (digital goods): `currency: "XTR"`
- **TON Connect** (web3): TON wallet payments
- **Stripe/YooKassa** (fiat): Card payments

## ðŸ¤– Agentic Commerce (Autonomous Checkout)
**Pattern:** AI-driven purchase fulfillment  
**Trend:** AI systems acting on behalf of the customer (Google/Render 2026)

### Autonomous Workflow
```python
# Agent handles price comparison and purchase
async def execute_autonomous_buy(product_id: str, max_price: float):
    # 1. Verification via Jules API
    is_safe = await jules.audit_merchant(product_id)
    if not is_safe: return "Safety Check Failed"

    # 2. Checkout Execution (Render MCP)
    order = await render.call_service(
        "checkout-agent",
        action="execute_purchase",
        params={"id": product_id, "limit": max_price}
    )
    
    # 3. Notification via Bot API
    await bot.send_message(user_id, f"âœ… Order {order.id} purchased autonomously.")
```

### Key Rules
- **Explicit Consent:** Never purchase without predefined user budget/limits.
- **Safety Audit:** Always run security check via `Jules` or `self-reflection` before transaction.
- **Verification:** User MUST receive immediate confirmation with transaction link.

## ðŸ”® Predictive Layer (ML Personalization)
**Pattern:** Anticipatory selection based on user behavior.

### Predictive Logic
- **Pre-fill Cart:** Analyze past behavior to suggest "Regular Items" (e.g., milk/bread) automatically.
- **Dynamic Pricing:** Adjust discounts based on high-intent signals (e.g., item viewed 3+ times).
- **Churn Prevention:** Trigger a "Surprise Gift" (Small Discount) if user starts to exit cart.

### Technical Implementation
```python
# Simple recommendation engine pattern
async def get_predictive_suggestions(user_id: str):
    history = await db.get_user_history(user_id)
    # Call ML model via Perplexity/Gemini to predict next need
    prediction = await ai_model.predict(history)
    return prediction.suggested_items
```

## Resources
- [Telegram Bot Payments](https://core.telegram.org/bots/payments)
- [Agentic Checkout Docs](https://commercetools.com/blog/agentic-commerce)
- [ML in E-commerce Trends](https://digitalsense.ai/blog/predictive-analytics)
ˆ *cascade08ˆ°*cascade08°ª*cascade08ª÷ *cascade08÷Â*cascade08Â‘*cascade0829file:///Users/user/.gemini/skills/fullstack/e-commerce.md