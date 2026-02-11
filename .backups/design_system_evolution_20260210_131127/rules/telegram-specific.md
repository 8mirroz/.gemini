# Telegram-Specific Development Rules

## Overview
This document contains Telegram Mini App (TMA) specific guidelines based on the NotebookLM "TG e-com" knowledge base (40 sources) and official Telegram documentation.

---

## 1. SDK Integration (MANDATORY)

### Initialize Telegram WebApp

**Every TMA MUST start with:**

```javascript
// main.tsx or App.tsx
import { useEffect } from 'react';

function App() {
  useEffect(() => {
    // CRITICAL: Signal ready state
    window.Telegram.WebApp.ready();
    
    // Expand to full height
    window.Telegram.WebApp.expand();
    
    // Enable closing confirmation
    window.Telegram.WebApp.enableClosingConfirmation();
  }, []);
  
  return <YourApp />;
}
```

### Access User Data

```typescript
interface TelegramUser {
  id: number;
  first_name: string;
  last_name?: string;
  username?: string;
  language_code?: string;
  photo_url?: string;
}

function getUserData(): TelegramUser | null {
  const webApp = window.Telegram?.WebApp;
  if (!webApp?.initDataUnsafe?.user) {
    console.error('Telegram WebApp not initialized');
    return null;
  }
  return webApp.initDataUnsafe.user;
}
```

---

## 2. Performance Targets (from NotebookLM)

> [!IMPORTANT]
> **API Latency:** < 100ms  
> **UI Load Time:** < 2 seconds  
> **Frame Rate:** 60 FPS for animations

### Optimization Strategies

1. **Code Splitting:**
```javascript
// React lazy loading
const ProductList = lazy(() => import('./ProductList'));
const CartPage = lazy(() => import('./CartPage'));
```

2. **Image Optimization:**
```javascript
// Use WebP with fallback
<picture>
  <source srcSet="/product.webp" type="image/webp" />
  <img src="/product.jpg" alt="Product" loading="lazy" />
</picture>
```

3. **API Response Caching:**
```typescript
// React Query
const { data } = useQuery({
  queryKey: ['products'],
  queryFn: fetchProducts,
  staleTime: 5 * 60 * 1000, // 5 minutes
  cacheTime: 10 * 60 * 1000
});
```

---

## 3. Native UI Components

### MainButton

**Use for primary actions (CTA):**

```typescript
import { useEffect } from 'react';

function CheckoutPage() {
  useEffect(() => {
    const webApp = window.Telegram.WebApp;
    
    // Configure MainButton
    webApp.MainButton.setText('Оформить заказ');
    webApp.MainButton.color = '#FF0000'; // Red
    webApp.MainButton.show();
    
    // Handle click
    const handleClick = () => {
      processCheckout();
    };
    webApp.MainButton.onClick(handleClick);
    
    // Cleanup
    return () => {
      webApp.MainButton.offClick(handleClick);
      webApp.MainButton.hide();
    };
  }, []);
  
  return <CartSummary />;
}
```

### BackButton

```typescript
function ProductDetails() {
  useEffect(() => {
    const webApp = window.Telegram.WebApp;
    
    webApp.BackButton.show();
    const handleBack = () => {
      navigate(-1); // React Router
    };
    webApp.BackButton.onClick(handleBack);
    
    return () => {
      webApp.BackButton.offClick(handleBack);
      webApp.BackButton.hide();
    };
  }, []);
}
```

### HapticFeedback

```typescript
// Success feedback
function addToCart(product) {
  cart.add(product);
  window.Telegram.WebApp.HapticFeedback.notificationOccurred('success');
}

// Error feedback
function handleError(error) {
  window.Telegram.WebApp.HapticFeedback.notificationOccurred('error');
}

// Selection feedback
function selectOption(option) {
  window.Telegram.WebApp.HapticFeedback.selectionChanged();
}
```

---

## 4. Theme Synchronization

### Detect Theme

```typescript
function useTheme() {
  const [theme, setTheme] = useState(window.Telegram.WebApp.colorScheme);
  
  useEffect(() => {
    const handleThemeChange = () => {
      setTheme(window.Telegram.WebApp.colorScheme);
    };
    
    window.Telegram.WebApp.onEvent('themeChanged', handleThemeChange);
    return () => {
      window.Telegram.WebApp.offEvent('themeChanged', handleThemeChange);
    };
  }, []);
  
  return theme; // 'light' | 'dark'
}
```

### Use Telegram Colors

```css
:root {
  --tg-theme-bg-color: var(--tg-theme-bg-color, #ffffff);
  --tg-theme-text-color: var(--tg-theme-text-color, #000000);
  --tg-theme-hint-color: var(--tg-theme-hint-color, #999999);
  --tg-theme-link-color: var(--tg-theme-link-color, #2481cc);
  --tg-theme-button-color: var(--tg-theme-button-color, #3390ec);
  --tg-theme-button-text-color: var(--tg-theme-button-text-color, #ffffff);
}

body {
  background-color: var(--tg-theme-bg-color);
  color: var(--tg-theme-text-color);
}
```

---

## 5. UX Patterns (NotebookLM Best Practices)

### Infinite Scroll for Catalog

```typescript
import { useInfiniteQuery } from '@tanstack/react-query';
import { useInView } from 'react-intersection-observer';

function ProductCatalog() {
  const { ref, inView } = useInView();
  
  const {
    data,
    fetchNextPage,
    hasNextPage,
    isFetchingNextPage
  } = useInfiniteQuery({
    queryKey: ['products'],
    queryFn: ({ pageParam = 1 }) => fetchProducts(pageParam),
    getNextPageParam: (lastPage) => lastPage.nextPage
  });
  
  useEffect(() => {
    if (inView && hasNextPage) {
      fetchNextPage();
    }
  }, [inView, hasNextPage, fetchNextPage]);
  
  return (
    <div>
      {data?.pages.map(page => 
        page.products.map(product => <ProductCard key={product.id} {...product} />)
      )}
      <div ref={ref}>{isFetchingNextPage && 'Loading...'}</div>
    </div>
  );
}
```

### Bottom Sheet for Cart

```typescript
import { Sheet } from 'react-modal-sheet';

function CartSheet({ isOpen, onClose }) {
  return (
    <Sheet isOpen={isOpen} onClose={onClose}>
      <Sheet.Container>
        <Sheet.Header />
        <Sheet.Content>
          <CartItems />
          <CartTotal />
        </Sheet.Content>
      </Sheet.Container>
      <Sheet.Backdrop onTap={onClose} />
    </Sheet>
  );
}
```

---

## 6. Payment Integration

### Telegram Stars (Digital Goods)

```python
from aiogram import Router, F
from aiogram.types import Message, LabeledPrice

router = Router()

@router.message(F.text == "buy_premium")
async def send_invoice(message: Message, bot):
    prices = [LabeledPrice(label="Premium доступ", amount=100)]  # 100 Stars
    
    await bot.send_invoice(
        chat_id=message.chat.id,
        title="Premium подписка",
        description="Доступ ко всем функциям на 1 месяц",
        payload="premium_1month",
        provider_token="",  # Empty for Stars
        currency="XTR",  # Telegram Stars currency code
        prices=prices
    )
```

### TON Connect (Web3)

```typescript
import { TonConnectButton, useTonWallet } from '@tonconnect/ui-react';

function PaymentPage() {
  const wallet = useTonWallet();
  
  async function sendTonPayment() {
    if (!wallet) return;
    
    const transaction = {
      validUntil: Math.floor(Date.now() / 1000) + 360,
      messages: [{
        address: MERCHANT_WALLET,
        amount: '1000000000', // 1 TON in nanotons
        payload: btoa(JSON.stringify({ order_id: '12345' }))
      }]
    };
    
    await wallet.sendTransaction(transaction);
  }
  
  return (
    <>
      <TonConnectButton />
      {wallet && <button onClick={sendTonPayment}>Оплатить TON</button>}
    </>
  );
}
```

---

## 7. Deployment Checklist

### Frontend (Vercel/Netlify)

- [ ] Build with `npm run build`
- [ ] Set `PUBLIC_URL` to your domain
- [ ] Configure `/newapp` in @BotFather with deployment URL
- [ ] Enable HTTPS (mandatory for Telegram)
- [ ] Set `X-Frame-Options: ALLOW-FROM https://web.telegram.org`

### Backend (Railway/VPS)

- [ ] Enable CORS for `https://t.me`
- [ ] Implement initData validation (security-rules.md)
- [ ] Set up database migrations
- [ ] Configure webhook for bot (if using)
- [ ] Monitor API latency (<100ms target)

---

## 8. Testing in Telegram Environment

### Local Development

```bash
# Use ngrok for HTTPS tunnel
ngrok http 3000

# Update @BotFather with ngrok URL
/newapp
> https://abc123.ngrok.io
```

### Cypress E2E Tests

```typescript
describe('Telegram Mini App', () => {
  beforeEach(() => {
    // Mock Telegram WebApp object
    cy.visit('/', {
      onBeforeLoad(win) {
        win.Telegram = {
          WebApp: {
            ready: cy.stub(),
            expand: cy.stub(),
            MainButton: {
              setText: cy.stub(),
              show: cy.stub(),
              onClick: cy.stub()
            },
            initDataUnsafe: {
              user: {
                id: 123456,
                first_name: 'Test User'
              }
            }
          }
        };
      }
    });
  });
  
  it('should display products', () => {
    cy.get('[data-testid="product-card"]').should('have.length.greaterThan', 0);
  });
});
```

---

## 9. Analytics Integration

### Telemetree (Telegram-native)

```typescript
import { telemetree } from '@telemetree/sdk';

telemetree.init(TELEMETREE_TOKEN);

function trackPurchase(orderId: string, amount: number) {
  telemetree.track('purchase', {
    order_id: orderId,
    amount: amount,
    currency: 'RUB'
  });
}
```

---

## 10. Common Pitfalls

### ❌ DON'T:
- Use `window.open()` → Use `window.Telegram.WebApp.openLink()`
- Rely on cookies → Use `localStorage` or backend sessions
- Ignore `viewport-fit=cover` → Mini Apps have safe areas
- Hard-code colors → Always sync with Telegram theme

### ✅ DO:
- Validate initData on server (HMAC-SHA256)
- Use MainButton for primary actions
- Implement haptic feedback for better UX
- Test on both iOS and Android Telegram

---

## References

- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Telegram WebApp SDK](https://core.telegram.org/bots/webapps)
- [NotebookLM "TG e-com" (40 sources)](https://notebooklm.google.com/notebook/ccbf54aa-a270-4c2c-902d-4e2e40b90894)
- [TON Connect](https://docs.ton.org/develop/dapps/ton-connect/overview)

---

## 11. User Account Automation & ToS

### 🛡️ Compliance Rules:
1. **No Spamming:** Strictly forbidden to use user account automation for mass messaging, unsolicited invites, or spam.
2. **Frequency Limits:** Avoid aggressive request rates that exceed human-like behavior. Maintain delays between actions (e.g., 2-5 seconds).
3. **Intent Preservation:** Automation must only be used for testing, debugging, or personal utility as defined in [Telegram ToS](https://core.telegram.org/api/terms).
4. **Credential Security:** Never commit `.session` files or plain-text `API_HASH` to version control. Use `.env.test` (ignored by git).
5. **Account Safety:** If account restricted or banned, stop all automation immediately and review logic.

### ❌ DON'T:
- Commit `.session` files to Git.
- Perform high-frequency actions via User API (e.g., polling faster than 1s).
- Use User API for mass marketing or scraping without authorization.

### ✅ DO:
- Use human-like delays (`asyncio.sleep`) between automated actions.
- Keep automation logic focused on specific test scenarios.
- Monitor account status via Telegram official app.
