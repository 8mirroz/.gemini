# Implementation Plan: Telegram Mini App - Optoviktools Online Store

## Overview

Building a production-ready Telegram Mini App e-commerce platform for browsing and purchasing products from optoviktools.ru catalog (excluding tools category). The app will be mobile-first, integrated with Telegram's payment system, and provide seamless shopping experience within Telegram.

---

## User Review Required

> [!IMPORTANT]
> **Data Source Strategy**
> The implementation uses web scraping to sync product data from optoviktools.ru. This requires:
> - Daily automated scraping for prices/availability
> - Image downloading and CDN storage
> - Compliance with robots.txt and rate limiting
> 
> **Alternative**: If official API access is available, this would be preferred for reliability and data freshness.

> [!WARNING]
> **Payment Integration**
> Multiple payment providers will be integrated (СБП, Яндекс.Касса, Telegram Payments). Each requires:
> - Separate merchant accounts
> - API credentials configuration
> - Compliance with payment regulations
> - User decision needed on which payment methods to prioritize

> [!IMPORTANT]
> **Deployment Costs**
> Production deployment requires:
> - VPS/Cloud hosting (~$20-50/month)
> - PostgreSQL database hosting
> - CDN for images (~$10-30/month)
> - Domain name (~$15/year)
> - SSL certificates (free via Let's Encrypt)
> - Estimated total: ~$40-100/month

---

## Tech Stack

### Frontend
- **Framework**: React 18 + TypeScript
- **Build Tool**: Vite 5
- **Styling**: TailwindCSS 3
- **State Management**: Zustand
- **Routing**: React Router 6
- **Telegram Integration**: @twa-dev/sdk
- **HTTP Client**: Axios
- **Form Validation**: React Hook Form + Zod
- **Image Optimization**: React Lazy Load Image Component

### Backend
- **Framework**: NestJS 10 (Node.js)
- **Language**: TypeScript
- **Database**: PostgreSQL 15
- **ORM**: TypeORM
- **Authentication**: JWT + Telegram WebApp validation
- **Validation**: class-validator
- **API Documentation**: Swagger/OpenAPI
- **Caching**: Redis (optional)

### Telegram Bot
- **Language**: Python 3.12+
- **Framework**: aiogram 3.x
- **Database**: Async PostgreSQL (asyncpg)
- **Task Queue**: APScheduler (for notifications)

### Data Scraping
- **Framework**: Python + Playwright (for JavaScript-heavy pages)
- **Fallback**: BeautifulSoup4 + requests
- **Image Processing**: Pillow
- **Storage**: S3-compatible (AWS S3 / DigitalOcean Spaces / Cloudflare R2)
- **Schedule**: APScheduler

### DevOps
- **Containerization**: Docker + Docker Compose
- **Frontend Hosting**: Vercel / Netlify
- **Backend Hosting**: Railway / Render / DigitalOcean
- **Database Hosting**: Managed PostgreSQL (Supabase / Railway / DigitalOcean)
- **CI/CD**: GitHub Actions
- **Monitoring**: Sentry (errors) + Uptime Robot

---

## Project Structure

```
telegram-mini-shop/
├── frontend/                 # React Telegram Mini App
│   ├── src/
│   │   ├── pages/           # Page components
│   │   ├── components/      # Reusable UI components
│   │   ├── stores/          # Zustand stores
│   │   ├── api/             # API client
│   │   ├── hooks/           # Custom React hooks
│   │   ├── utils/           # Utilities
│   │   ├── types/           # TypeScript types
│   │   ├── assets/          # Static assets
│   │   └── App.tsx
│   ├── public/
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   └── tsconfig.json
│
├── backend/                  # NestJS API
│   ├── src/
│   │   ├── modules/
│   │   │   ├── products/
│   │   │   ├── categories/
│   │   │   ├── orders/
│   │   │   ├── cart/
│   │   │   ├── users/
│   │   │   ├── auth/
│   │   │   └── webhooks/
│   │   ├── common/          # Shared code
│   │   ├── config/          # Configuration
│   │   ├── database/        # Database config
│   │   └── main.ts
│   ├── package.json
│   ├── tsconfig.json
│   └── nest-cli.json
│
├── bot/                      # Telegram Bot (aiogram)
│   ├── bot/
│   │   ├── handlers/        # Message handlers
│   │   ├── keyboards/       # Inline keyboards
│   │   ├── states/          # FSM states
│   │   ├── services/        # Business logic
│   │   ├── db/              # Database models
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── scraper/                  # Data scraper
│   ├── scraper/
│   │   ├── parsers/         # Site-specific parsers
│   │   ├── models.py        # Data models
│   │   ├── storage.py       # Database/file storage
│   │   ├── scheduler.py     # Cron jobs
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── shared/                   # Shared types/constants
│   └── types/
│
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Database Schema

### Categories Table
```sql
CREATE TABLE categories (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  slug VARCHAR(255) UNIQUE NOT NULL,
  parent_id UUID REFERENCES categories(id),
  description TEXT,
  image_url VARCHAR(500),
  sort_order INTEGER DEFAULT 0,
  is_active BOOLEAN DEFAULT true,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_categories_parent ON categories(parent_id);
CREATE INDEX idx_categories_slug ON categories(slug);
```

### Products Table
```sql
CREATE TABLE products (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  category_id UUID REFERENCES categories(id) NOT NULL,
  external_id VARCHAR(255) UNIQUE, -- ID from optoviktools
  name VARCHAR(500) NOT NULL,
  slug VARCHAR(500) UNIQUE NOT NULL,
  description TEXT,
  short_description VARCHAR(1000),
  price DECIMAL(10, 2) NOT NULL,
  old_price DECIMAL(10, 2), -- For discounts
  currency VARCHAR(3) DEFAULT 'RUB',
  images JSONB DEFAULT '[]', -- Array of image URLs
  attributes JSONB DEFAULT '{}', -- {size: [], color: [], season: []}
  specifications JSONB DEFAULT '{}', -- Technical specs
  is_available BOOLEAN DEFAULT true,
  stock_quantity INTEGER DEFAULT 0,
  view_count INTEGER DEFAULT 0,
  sort_order INTEGER DEFAULT 0,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  scraped_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_products_category ON products(category_id);
CREATE INDEX idx_products_slug ON products(slug);
CREATE INDEX idx_products_price ON products(price);
CREATE INDEX idx_products_available ON products(is_available);
CREATE INDEX idx_products_external ON products(external_id);
```

### Users Table
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  telegram_id BIGINT UNIQUE NOT NULL,
  username VARCHAR(255),
  first_name VARCHAR(255),
  last_name VARCHAR(255),
  phone VARCHAR(50),
  language_code VARCHAR(10) DEFAULT 'ru',
  is_bot BOOLEAN DEFAULT false,
  is_premium BOOLEAN DEFAULT false,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  last_active_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_telegram ON users(telegram_id);
```

### Cart Table
```sql
CREATE TABLE cart_items (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  product_id UUID REFERENCES products(id) ON DELETE CASCADE,
  quantity INTEGER NOT NULL DEFAULT 1,
  selected_attributes JSONB DEFAULT '{}', -- {size: "XL", color: "Red"}
  price_snapshot DECIMAL(10, 2) NOT NULL, -- Price at time of adding
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(user_id, product_id, selected_attributes)
);

CREATE INDEX idx_cart_user ON cart_items(user_id);
```

### Orders Table
```sql
CREATE TABLE orders (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) NOT NULL,
  order_number VARCHAR(50) UNIQUE NOT NULL,
  status VARCHAR(50) NOT NULL DEFAULT 'pending', -- pending, confirmed, processing, shipped, delivered, cancelled
  payment_status VARCHAR(50) DEFAULT 'pending', -- pending, paid, failed, refunded
  payment_method VARCHAR(100), -- telegram_payments, sbp, yandex, invoice, cash
  
  -- Customer info
  customer_name VARCHAR(255) NOT NULL,
  customer_phone VARCHAR(50) NOT NULL,
  delivery_address TEXT NOT NULL,
  comment TEXT,
  
  -- Pricing
  subtotal DECIMAL(10, 2) NOT NULL,
  delivery_cost DECIMAL(10, 2) DEFAULT 0,
  discount DECIMAL(10, 2) DEFAULT 0,
  total DECIMAL(10, 2) NOT NULL,
  currency VARCHAR(3) DEFAULT 'RUB',
  
  -- Timestamps
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  confirmed_at TIMESTAMP,
  delivered_at TIMESTAMP
);

CREATE INDEX idx_orders_user ON orders(user_id);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_orders_number ON orders(order_number);
```

### Order Items Table
```sql
CREATE TABLE order_items (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id UUID REFERENCES orders(id) ON DELETE CASCADE,
  product_id UUID REFERENCES products(id),
  product_name VARCHAR(500) NOT NULL, -- Snapshot
  product_image VARCHAR(500),
  selected_attributes JSONB DEFAULT '{}',
  quantity INTEGER NOT NULL,
  unit_price DECIMAL(10, 2) NOT NULL,
  total_price DECIMAL(10, 2) NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_order_items_order ON order_items(order_id);
```

### Favorites Table (Optional)
```sql
CREATE TABLE favorites (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,
  product_id UUID REFERENCES products(id) ON DELETE CASCADE,
  created_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(user_id, product_id)
);

CREATE INDEX idx_favorites_user ON favorites(user_id);
```

---

## API Endpoints

### Categories
- `GET /api/v1/categories` - Get category tree
- `GET /api/v1/categories/:id` - Get category details
- `GET /api/v1/categories/:id/products` - Get products in category

### Products
- `GET /api/v1/products` - List products (with pagination, filters, sort)
  - Query params: `?page=1&limit=20&category=uuid&minPrice=100&maxPrice=5000&attributes[size]=XL&sort=price_asc`
- `GET /api/v1/products/:id` - Get product details
- `GET /api/v1/products/search` - Search products
  - Query params: `?q=жилет&category=uuid`
- `GET /api/v1/products/featured` - Get featured products (optional)

### Cart
- `GET /api/v1/cart` - Get user cart
  - Auth: Telegram initData
- `POST /api/v1/cart` - Add item to cart
  ```json
  {
    "productId": "uuid",
    "quantity": 1,
    "selectedAttributes": {"size": "XL", "color": "Orange"}
  }
  ```
- `PUT /api/v1/cart/:itemId` - Update cart item quantity
- `DELETE /api/v1/cart/:itemId` - Remove item from cart
- `DELETE /api/v1/cart` - Clear cart

### Orders
- `POST /api/v1/orders` - Create order
  ```json
  {
    "customerName": "Иван Иванов",
    "customerPhone": "+79001234567",
    "deliveryAddress": "Москва, ул. Ленина, д. 1",
    "comment": "Позвонить за час",
    "paymentMethod": "sbp"
  }
  ```
- `GET /api/v1/orders` - Get user orders
- `GET /api/v1/orders/:id` - Get order details

### Auth
- `POST /api/v1/auth/telegram` - Validate Telegram user
  ```json
  {
    "initData": "query_id=...&user=...&hash=..."
  }
  ```
  Response:
  ```json
  {
    "user": {...},
    "token": "jwt-token"
  }
  ```

### Webhooks
- `POST /api/v1/webhooks/telegram` - Telegram bot webhook
- `POST /api/v1/webhooks/payment` - Payment provider callbacks

### User (Optional)
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update user profile
- `GET /api/v1/users/me/favorites` - Get user favorites
- `POST /api/v1/users/me/favorites/:productId` - Add to favorites
- `DELETE /api/v1/users/me/favorites/:productId` - Remove from favorites

---

## Frontend Architecture

### Component Structure

```
src/
├── pages/
│   ├── HomePage.tsx                # Main landing
│   ├── CategoriesPage.tsx          # Category tree
│   ├── ProductListPage.tsx         # Product grid with filters
│   ├── ProductDetailPage.tsx       # Single product
│   ├── CartPage.tsx                # Shopping cart
│   ├── CheckoutPage.tsx            # Order form
│   ├── OrdersPage.tsx              # Order history
│   └── ProfilePage.tsx             # User profile
│
├── components/
│   ├── layout/
│   │   ├── AppLayout.tsx           # Main wrapper
│   │   ├── Header.tsx              # Top bar with back button
│   │   ├── BottomNav.tsx           # Bottom navigation
│   │   └── LoadingSkeleton.tsx     # Loading states
│   │
│   ├── products/
│   │   ├── ProductCard.tsx         # Product in grid
│   │   ├── ProductGrid.tsx         # Grid container
│   │   ├── ProductGallery.tsx      # Image carousel
│   │   ├── ProductOptions.tsx      # Size/color selectors
│   │   ├── QuantitySelector.tsx    # +/- buttons
│   │   └── ProductPrice.tsx        # Price display
│   │
│   ├── categories/
│   │   ├── CategoryTree.tsx        # Hierarchical list
│   │   ├── CategoryCard.tsx        # Category item
│   │   └── SubcategoryList.tsx     # Expandable subcategories
│   │
│   ├── filters/
│   │   ├── FilterPanel.tsx         # Filter sidebar/modal
│   │   ├── PriceRangeFilter.tsx    # Min/max price
│   │   ├── AttributeFilter.tsx     # Size/color checkboxes
│   │   ├── SortDropdown.tsx        # Sort options
│   │   └── ActiveFilters.tsx       # Applied filters chips
│   │
│   ├── cart/
│   │   ├── CartItem.tsx            # Item in cart
│   │   ├── CartSummary.tsx         # Total, checkout button
│   │   └── EmptyCart.tsx           # Empty state
│   │
│   ├── checkout/
│   │   ├── CheckoutForm.tsx        # Multi-step form
│   │   ├── DeliveryForm.tsx        # Address input
│   │   ├── PaymentSelector.tsx     # Payment method picker
│   │   └── OrderSummary.tsx        # Final review
│   │
│   ├── orders/
│   │   ├── OrderCard.tsx           # Order in list
│   │   ├── OrderStatus.tsx         # Status badge
│   │   └── OrderDetails.tsx        # Full order view
│   │
│   └── common/
│       ├── Button.tsx              # Styled button
│       ├── Input.tsx               # Form input
│       ├── Select.tsx              # Dropdown
│       ├── Modal.tsx               # Modal dialog
│       ├── Badge.tsx               # Status badge
│       ├── Toast.tsx               # Notifications
│       ├── SearchBar.tsx           # Search input
│       └── InfiniteScroll.tsx      # Pagination component
│
├── stores/
│   ├── cartStore.ts                # Cart state (Zustand)
│   ├── userStore.ts                # User state
│   ├── productStore.ts             # Product cache
│   └── uiStore.ts                  # UI state (modals, loading)
│
├── api/
│   ├── client.ts                   # Axios instance
│   ├── categories.ts               # Category API calls
│   ├── products.ts                 # Product API calls
│   ├── cart.ts                     # Cart API calls
│   ├── orders.ts                   # Order API calls
│   └── auth.ts                     # Auth API calls
│
├── hooks/
│   ├── useTelegram.ts              # Telegram SDK wrapper
│   ├── useProducts.ts              # Products data fetching
│   ├── useCart.ts                  # Cart operations
│   ├── useOrders.ts                # Orders data
│   └── useInfiniteScroll.ts        # Infinite scroll logic
│
├── utils/
│   ├── telegram.ts                 # Telegram helpers
│   ├── format.ts                   # Price, date formatting
│   ├── validation.ts               # Form validation
│   └── storage.ts                  # LocalStorage helpers
│
└── types/
    ├── product.ts                  # Product types
    ├── category.ts                 # Category types
    ├── cart.ts                     # Cart types
    ├── order.ts                    # Order types
    └── user.ts                     # User types
```

### Key Frontend Features

#### Telegram Integration
```typescript
// src/hooks/useTelegram.ts
import { useEffect } from 'react';
import WebApp from '@twa-dev/sdk';

export const useTelegram = () => {
  useEffect(() => {
    WebApp.ready();
    WebApp.expand();
    WebApp.enableClosingConfirmation();
  }, []);

  return {
    user: WebApp.initDataUnsafe.user,
    initData: WebApp.initData,
    MainButton: WebApp.MainButton,
    BackButton: WebApp.BackButton,
    themeParams: WebApp.themeParams,
    close: WebApp.close,
  };
};
```

#### Cart Store (Zustand)
```typescript
// src/stores/cartStore.ts
import create from 'zustand';
import { persist } from 'zustand/middleware';

interface CartItem {
  id: string;
  product: Product;
  quantity: number;
  selectedAttributes: Record<string, string>;
}

interface CartStore {
  items: CartItem[];
  addItem: (product: Product, quantity: number, attributes: Record<string, string>) => void;
  removeItem: (itemId: string) => void;
  updateQuantity: (itemId: string, quantity: number) => void;
  clearCart: () => void;
  total: () => number;
}

export const useCartStore = create<CartStore>()(
  persist(
    (set, get) => ({
      items: [],
      addItem: (product, quantity, attributes) => {
        // Implementation
      },
      removeItem: (itemId) => {
        set((state) => ({
          items: state.items.filter((item) => item.id !== itemId),
        }));
      },
      updateQuantity: (itemId, quantity) => {
        // Implementation
      },
      clearCart: () => set({ items: [] }),
      total: () => {
        return get().items.reduce((sum, item) => sum + item.product.price * item.quantity, 0);
      },
    }),
    {
      name: 'cart-storage',
    }
  )
);
```

---

## Telegram Bot Integration

### Bot Structure
```python
# bot/bot/main.py
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

bot = Bot(token=config.BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# Register routers
dp.include_router(start_router)
dp.include_router(orders_router)
dp.include_router(admin_router)

# Start webhook
await dp.start_webhook(
    webhook_url=f"{config.WEBHOOK_URL}/api/v1/webhooks/telegram"
)
```

### Mini App Button
```python
# bot/bot/handlers/start.py
from aiogram import Router, F
from aiogram.types import Message, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()

@router.message(F.text == "/start")
async def cmd_start(message: Message):
    kb = InlineKeyboardBuilder()
    kb.button(
        text="🛍 Открыть магазин",
        web_app=WebAppInfo(url="https://your-mini-app.vercel.app")
    )
    
    await message.answer(
        "Добро пожаловать в интернет-магазин Optoviktools!\n\n"
        "Нажмите кнопку ниже, чтобы открыть каталог:",
        reply_markup=kb.as_markup()
    )
```

### Order Processing
```python
# bot/bot/services/order_service.py
async def process_order(order_data: dict):
    """Process order received from Mini App"""
    # Save to database
    order = await db.create_order(order_data)
    
    # Send confirmation to user
    await bot.send_message(
        chat_id=order_data['telegram_id'],
        text=f"✅ Заказ #{order.number} принят!\n\n"
             f"Сумма: {order.total} ₽\n"
             f"Статус: В обработке"
    )
    
    # Notify admin
    await bot.send_message(
        chat_id=config.ADMIN_CHAT_ID,
        text=f"🆕 Новый заказ #{order.number}\n\n"
             f"Клиент: {order.customer_name}\n"
             f"Телефон: {order.customer_phone}\n"
             f"Сумма: {order.total} ₽"
    )
```

---

## Data Scraping Strategy

### Scraper Architecture
```python
# scraper/scraper/parsers/optoviktools_parser.py
import asyncio
from playwright.async_api import async_playwright

class OptoviktoolsParser:
    BASE_URL = "https://optoviktools.ru"
    
    async def scrape_categories(self):
        """Scrape category tree"""
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            await page.goto(f"{self.BASE_URL}/catalog")
            
            # Parse category menu
            categories = await page.evaluate("""
                () => {
                    // Extract category structure
                    const items = document.querySelectorAll('.category-item');
                    return Array.from(items).map(item => ({
                        name: item.textContent,
                        url: item.href,
                        // ...
                    }));
                }
            """)
            
            # Filter out tools category
            filtered = [c for c in categories if 'инструмент' not in c['name'].lower()]
            
            await browser.close()
            return filtered
    
    async def scrape_products(self, category_url: str):
        """Scrape products from category"""
        # Implementation
        pass
    
    async def scrape_product_detail(self, product_url: str):
        """Scrape single product details"""
        # Implementation
        pass
```

### Sync Schedule
```python
# scraper/scraper/scheduler.py
from apscheduler.schedulers.asyncio import AsyncIOScheduler

scheduler = AsyncIOScheduler()

# Full catalog sync - weekly
scheduler.add_job(
    scrape_full_catalog,
    'cron',
    day_of_week='sun',
    hour=2,
    minute=0
)

# Price/availability update - daily
scheduler.add_job(
    scrape_prices_and_availability,
    'cron',
    hour=3,
    minute=0
)

scheduler.start()
```

---

## Payment Integration

### Telegram Payments
```typescript
// Frontend: Create invoice
const checkout = async () => {
  const response = await api.post('/orders', orderData);
  const invoice = response.data.invoice;
  
  WebApp.MainButton.text = 'Оплатить';
  WebApp.MainButton.show();
  WebApp.MainButton.onClick(() => {
    WebApp.openInvoice(invoice.url, (status) => {
      if (status === 'paid') {
        // Order confirmed
        navigate('/orders/' + response.data.id);
      }
    });
  });
};
```

```python
# Backend: Generate invoice
from aiogram.types import LabeledPrice

async def create_telegram_invoice(order_id: str, amount: int):
    prices = [LabeledPrice(label="Заказ", amount=amount * 100)]  # kopecks
    
    invoice_link = await bot.create_invoice_link(
        title=f"Заказ #{order_id}",
        description="Оплата заказа в Optoviktools",
        payload=order_id,
        provider_token=config.PAYMENT_PROVIDER_TOKEN,
        currency="RUB",
        prices=prices
    )
    
    return invoice_link
```

### СБП (Faster Payments System)
```typescript
// Integration with SBP provider (e.g., YooKassa)
const createSBPPayment = async (orderId: string, amount: number) => {
  const response = await fetch('https://api.yookassa.ru/v3/payments', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Idempotence-Key': orderId,
      'Authorization': `Basic ${btoa(shopId + ':' + secretKey)}`
    },
    body: JSON.stringify({
      amount: { value: amount, currency: 'RUB' },
      confirmation: { type: 'redirect', return_url: 'tg://resolve' },
      capture: true,
      description: `Заказ #${orderId}`,
      payment_method_data: { type: 'sbp' }
    })
  });
  
  const payment = await response.json();
  return payment.confirmation.confirmation_url;
};
```

---

## Security Considerations

### Telegram User Validation
```typescript
// backend/src/modules/auth/telegram-auth.service.ts
import * as crypto from 'crypto';

export class TelegramAuthService {
  validateInitData(initData: string): boolean {
    const params = new URLSearchParams(initData);
    const hash = params.get('hash');
    params.delete('hash');
    
    const dataCheckString = Array.from(params.entries())
      .sort(([a], [b]) => a.localeCompare(b))
      .map(([key, value]) => `${key}=${value}`)
      .join('\n');
    
    const secretKey = crypto
      .createHmac('sha256', 'WebAppData')
      .update(this.botToken)
      .digest();
    
    const calculatedHash = crypto
      .createHmac('sha256', secretKey)
      .update(dataCheckString)
      .digest('hex');
    
    return calculatedHash === hash;
  }
}
```

### Rate Limiting
```typescript
// backend/src/common/guards/rate-limit.guard.ts
import { ThrottlerGuard } from '@nestjs/throttler';

@Injectable()
export class CustomThrottlerGuard extends ThrottlerGuard {
  protected getTracker(req: Record<string, any>): string {
    // Rate limit by Telegram user ID
    return req.user?.telegram_id || req.ip;
  }
}
```

### Input Validation
```typescript
// backend/src/modules/orders/dto/create-order.dto.ts
import { IsString, IsPhoneNumber, IsEnum, Min, Max } from 'class-validator';

export class CreateOrderDto {
  @IsString()
  @MinLength(2)
  @MaxLength(255)
  customerName: string;
  
  @IsPhoneNumber('RU')
  customerPhone: string;
  
  @IsString()
  @MinLength(10)
  deliveryAddress: string;
  
  @IsEnum(['telegram_payments', 'sbp', 'yandex', 'invoice', 'cash'])
  paymentMethod: string;
}
```

---

## Deployment Strategy

### Frontend (Vercel)
```bash
# vercel.json
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist",
  "framework": "vite",
  "env": {
    "VITE_API_URL": "@api-url",
    "VITE_BOT_USERNAME": "@bot-username"
  }
}
```

### Backend (Docker)
```dockerfile
# backend/Dockerfile
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY package.json ./
EXPOSE 3000
CMD ["node", "dist/main.js"]
```

### Docker Compose (Development)
```yaml
# docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: telegram_shop
      POSTGRES_USER: shop_user
      POSTGRES_PASSWORD: shop_password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  backend:
    build: ./backend
    ports:
      - "3000:3000"
    depends_on:
      - postgres
    environment:
      DATABASE_URL: postgres://shop_user:shop_password@postgres:5432/telegram_shop
      BOT_TOKEN: ${BOT_TOKEN}
      JWT_SECRET: ${JWT_SECRET}
  
  bot:
    build: ./bot
    depends_on:
      - postgres
      - backend
    environment:
      BOT_TOKEN: ${BOT_TOKEN}
      DATABASE_URL: postgres://shop_user:shop_password@postgres:5432/telegram_shop
      API_URL: http://backend:3000
  
  scraper:
    build: ./scraper
    depends_on:
      - postgres
    environment:
      DATABASE_URL: postgres://shop_user:shop_password@postgres:5432/telegram_shop
      S3_BUCKET: ${S3_BUCKET}
      S3_ACCESS_KEY: ${S3_ACCESS_KEY}

volumes:
  postgres_data:
```

---

## Verification Plan

### Automated Tests

#### Backend API Tests
```bash
# Unit tests with Jest
npm test

# Integration tests
npm run test:e2e

# Coverage report
npm run test:cov
```

#### Frontend Component Tests
```bash
# Vitest unit tests
npm run test

# Coverage
npm run test:coverage
```

#### E2E Tests with Playwright
```typescript
// tests/e2e/checkout-flow.spec.ts
import { test, expect } from '@playwright/test';

test('complete checkout flow', async ({ page }) => {
  // Navigate to Mini App
  await page.goto('https://your-mini-app.vercel.app');
  
  // Browse products
  await page.click('text=Сигнальные жилеты');
  
  // Add to cart
  await page.click('.product-card:first-child');
  await page.click('text=Добавить в корзину');
  
  // Checkout
  await page.click('text=Корзина');
  await page.click('text=Оформить заказ');
  
  // Fill form
  await page.fill('[name="customerName"]', 'Тест Тестов');
  await page.fill('[name="customerPhone"]', '+79001234567');
  await page.fill('[name="deliveryAddress"]', 'Москва, ул. Тестовая, 1');
  
  // Submit
  await page.click('text=Подтвердить заказ');
  
  // Verify success
  await expect(page.locator('text=Заказ оформлен')).toBeVisible();
});
```

### Manual Verification

1. **Telegram Mobile App Testing**
   - Open Mini App on iOS/Android
   - Test all user flows
   - Verify theme integration
   - Test MainButton/BackButton behavior

2. **Payment Testing**
   - Test each payment method in sandbox mode
   - Verify order confirmation
   - Test failed payment handling

3. **Performance Testing**
   - Lighthouse score > 90
   - Page load time < 2s
   - Image optimization check

4. **Cross-Device Testing**
   - iOS (Safari)
   - Android (Chrome)
   - Different screen sizes

### Screenshots & Recordings

- Product browsing flow
- Add to cart animation
- Checkout process
- Payment confirmation
- Order history

---

## Timeline Estimate

- **Phase 1-2: Planning & Setup** - 2 days
- **Phase 3: Backend Development** - 4 days
- **Phase 4: Data Scraping** - 3 days
- **Phase 5: Frontend Development** - 7 days
- **Phase 6: Bot Integration** - 2 days
- **Phase 7: Payment Integration** - 3 days
- **Phase 8: Testing** - 3 days
- **Phase 9: Deployment** - 2 days
- **Phase 10: Documentation** - 1 day

**Total: ~27 days** (with parallel work, can be compressed to ~15-20 days)

---

## Next Steps

1. ✅ Review and approve this implementation plan
2. Initialize project workspace and folder structure
3. Begin parallel development:
   - **Agent 1**: Frontend setup and core components
   - **Agent 2**: Backend API and database
   - **Agent 3**: Bot integration and scraper
4. Continuous integration and testing throughout
