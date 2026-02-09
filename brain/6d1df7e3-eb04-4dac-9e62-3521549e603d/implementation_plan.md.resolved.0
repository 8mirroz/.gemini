# TGShiva - Implementation Plan

## Overview
**Проект:** AI-Powered Telegram E-Commerce Platform  
**Тестовый клиент:** optoviktools.ru  
**Название бота:** @OptovikAppBot  
**Бюджет:** $0 (бесплатные сервисы + локальная разработка)  
**Срок MVP:** 6 недель

---

## User Review Required

> [!CAUTION]
> **Bot Token Security**  
> Токен бота был опубликован публично! Необходимо:
> 1. Выполнить `/revoke` в @BotFather
> 2. Получить новый токен
> 3. Сохранить в `.env` файл

> [!IMPORTANT]
> **Перед парсингом optoviktools.ru**  
> Парсинг сайта без разрешения владельца - серая зона. Рекомендую:
> - Получить письменное согласие от владельца optoviktools.ru
> - Или использовать их API/выгрузку если доступна
> - Альтернатива: создать mock данные для тестирования

> [!WARNING]
> **AI Agent на личном аккаунте**  
> Использование Telethon для автоматизации несет риски бана.
> Я буду запрашивать разрешение перед каждым активным действием.

---

## Architecture Overview

```mermaid
graph TB
    subgraph "Telegram"
        TG_USER[👤 User]
        TG_BOT[🤖 @OptovikAppBot]
        TG_AGENT[🤖 AI Agent<br/>Personal Account]
        MINI_APP[📱 Mini App]
    end

    subgraph "Frontend (Vercel)"
        REACT[React + Vite]
        TG_SDK[Telegram WebApp SDK]
    end

    subgraph "Backend (Render)"
        FASTAPI[FastAPI]
        AIOGRAM[aiogram 3.x]
        TELETHON[Telethon Client]
    end

    subgraph "Database (Supabase)"
        POSTGRES[(PostgreSQL)]
        STORAGE[File Storage]
    end

    subgraph "AI (Google)"
        GEMINI[Gemini API]
    end

    subgraph "External (Mock)"
        CRM_1C[1C Mock API]
    end

    TG_USER --> TG_BOT
    TG_USER --> MINI_APP
    TG_AGENT --> TG_USER
    
    MINI_APP --> REACT
    REACT --> TG_SDK
    REACT --> FASTAPI
    
    TG_BOT --> AIOGRAM
    AIOGRAM --> FASTAPI
    
    TG_AGENT --> TELETHON
    TELETHON --> GEMINI
    TELETHON --> FASTAPI
    
    FASTAPI --> POSTGRES
    FASTAPI --> STORAGE
    FASTAPI --> CRM_1C
```

---

## Proposed Changes

### Component 1: Project Structure

#### [NEW] Project Root
```
/Volumes/Macintosh HD - Data/IDE/TGapp/tgshiva/
├── frontend/              # React + Vite Mini App
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── styles/
│   ├── public/
│   └── package.json
├── backend/               # FastAPI Backend
│   ├── app/
│   │   ├── api/
│   │   ├── models/
│   │   ├── services/
│   │   └── core/
│   ├── requirements.txt
│   └── Dockerfile
├── bot/                   # Telegram Bot (aiogram)
│   ├── handlers/
│   ├── keyboards/
│   ├── middlewares/
│   └── main.py
├── agent/                 # AI Sales Agent (Telethon)
│   ├── client.py
│   ├── ai_engine.py
│   └── knowledge_base/
├── scripts/               # Utility scripts
│   ├── parse_optoviktools.py
│   ├── seed_database.py
│   └── export_data.py
├── data/                  # Parsed data & assets
│   ├── products.json
│   └── images/
├── docker-compose.yml
├── .env.example
└── README.md
```

---

### Component 2: Database Schema (Supabase)

#### [NEW] SQL Schema
```sql
-- Categories
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    parent_id UUID REFERENCES categories(id),
    image_url TEXT,
    sort_order INT DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Products
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(500) NOT NULL,
    slug VARCHAR(500) UNIQUE NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    old_price DECIMAL(10,2),
    sku VARCHAR(100),
    category_id UUID REFERENCES categories(id),
    images JSONB DEFAULT '[]',
    specifications JSONB DEFAULT '{}',
    in_stock BOOLEAN DEFAULT true,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Users (Telegram)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    telegram_id BIGINT UNIQUE NOT NULL,
    username VARCHAR(255),
    first_name VARCHAR(255),
    last_name VARCHAR(255),
    phone VARCHAR(50),
    email VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Orders
CREATE TABLE orders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_number SERIAL,
    user_id UUID REFERENCES users(id),
    status VARCHAR(50) DEFAULT 'pending',
    total DECIMAL(10,2) NOT NULL,
    shipping_address JSONB,
    payment_method VARCHAR(50),
    notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Order Items
CREATE TABLE order_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID REFERENCES orders(id) ON DELETE CASCADE,
    product_id UUID REFERENCES products(id),
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Agent Conversations (for AI agent)
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    telegram_user_id BIGINT NOT NULL,
    messages JSONB DEFAULT '[]',
    status VARCHAR(50) DEFAULT 'active',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Blacklist (opt-out users)
CREATE TABLE blacklist (
    telegram_id BIGINT PRIMARY KEY,
    reason VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

### Component 3: Backend API (FastAPI)

#### [NEW] [main.py](file:///Volumes/Macintosh%20HD%20-%20Data/IDE/TGapp/tgshiva/backend/app/main.py)
- FastAPI app initialization
- CORS middleware for Telegram
- Supabase client connection
- Health check endpoint

#### [NEW] API Routes
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/categories` | List all categories |
| GET | `/api/products` | List products (paginated, filtered) |
| GET | `/api/products/{id}` | Get product details |
| POST | `/api/cart` | Add to cart |
| GET | `/api/cart` | Get cart items |
| PUT | `/api/cart/{id}` | Update cart item |
| DELETE | `/api/cart/{id}` | Remove from cart |
| POST | `/api/orders` | Create order |
| GET | `/api/orders` | Get user orders |
| GET | `/api/orders/{id}` | Get order details |
| POST | `/api/webhook/telegram` | Bot webhook |
| POST | `/api/crm/1c` | 1C mock integration |

---

### Component 4: Frontend (React + Vite)

#### [NEW] Core Components
```
src/
├── components/
│   ├── ui/                    # shadcn-style base components
│   │   ├── Button.tsx
│   │   ├── Card.tsx
│   │   ├── Input.tsx
│   │   └── Modal.tsx
│   ├── CategoryTabs.tsx       # Horizontal category scroll
│   ├── ProductCard.tsx        # Product grid item
│   ├── ProductDetail.tsx      # Product modal
│   ├── CartDrawer.tsx         # Slide-in cart
│   ├── CheckoutForm.tsx       # Order form
│   └── OrderConfirmation.tsx
├── pages/
│   ├── Home.tsx               # Main catalog
│   ├── Product.tsx            # Product detail page
│   ├── Cart.tsx               # Cart page
│   ├── Checkout.tsx           # Checkout page
│   └── OrderSuccess.tsx
├── hooks/
│   ├── useTelegram.ts         # Telegram WebApp SDK hook
│   ├── useCart.ts             # Cart state management
│   └── useProducts.ts         # Products data fetching
└── services/
    └── api.ts                 # API client
```

---

### Component 5: Telegram Bot (aiogram)

#### [NEW] Bot Handlers
```python
# Commands
/start    → Welcome + Mini App WebApp button
/help     → Help text
/catalog  → Inline categories with deeplinks
/orders   → User order history
/support  → Contact info

# Callbacks
order_status_{id}  → Order status update
category_{slug}    → Open Mini App with category
```

---

### Component 6: AI Sales Agent (Telethon)

#### [NEW] Agent Architecture
```python
# agent/client.py
- Telethon UserClient initialization
- Event handlers for incoming messages
- Anti-ban rate limiting (max 20 msg/day for test)
- Typing simulation (5-20 sec delay)

# agent/ai_engine.py
- Gemini API integration
- Product knowledge base loading
- FAQ responses
- Conversation context management

# agent/safety.py
- Blacklist check before response
- Opt-out keyword detection ("стоп", "отписаться")
- FloodWait error handling
- Daily message limit
```

---

## MCP Integration Strategy

| Server | Usage |
|--------|-------|
| `context7` | Documentation lookup for Telegram API, aiogram, FastAPI |
| `mcp-playwright` | E2E testing Mini App in browser |
| `magic-21st` | Generate UI components (cards, buttons, modals) |
| `magic-ui` | Animation components if needed |
| `supabase-mcp` | Database queries and schema management |
| `sequential-thinking` | Complex architecture decisions |
| `git` | Version control and branching |
| `gemini` | AI responses for sales agent |

---

## Verification Plan

### Automated Tests

1. **Backend API Tests (pytest)**
   ```bash
   pytest backend/tests/ -v
   ```
   - CRUD operations
   - Auth validation
   - Error handling

2. **Frontend Tests (Vitest)**
   ```bash
   npm run test
   ```
   - Component rendering
   - Hook behavior
   - API mocking

3. **E2E Browser Tests (Playwright)**
   ```bash
   npx playwright test
   ```
   - Full user journey
   - Cart flow
   - Checkout process

### Manual Verification

1. **Telegram Mini App**
   - Open in Telegram Desktop/Mobile
   - Test on iOS and Android
   - Verify theme colors adaptation

2. **Bot Commands**
   - Test all commands
   - Verify Mini App button opens correctly

3. **AI Agent (with explicit permission)**
   - Send test message
   - Verify response quality
   - Check anti-ban measures

---

## Environment Variables Template

```env
# Telegram Bot
TELEGRAM_BOT_TOKEN=your_new_token_here
TELEGRAM_WEBHOOK_URL=https://your-backend.com/api/webhook/telegram

# Telethon (AI Agent)
TELEGRAM_API_ID=your_api_id
TELEGRAM_API_HASH=your_api_hash
TELEGRAM_PHONE=+7xxxxxxxxxx

# Supabase
SUPABASE_URL=https://xxx.supabase.co
SUPABASE_ANON_KEY=your_anon_key
SUPABASE_SERVICE_KEY=your_service_key

# Google Gemini
GOOGLE_API_KEY=your_gemini_api_key

# App
FRONTEND_URL=https://your-frontend.vercel.app
BACKEND_URL=https://your-backend.onrender.com
ENVIRONMENT=development
```

---

## Free Tier Deployment Strategy

| Service | Tier | Limits |
|---------|------|--------|
| **Vercel** | Hobby | 100GB bandwidth/month |
| **Render** | Free | 750 hours/month, sleeps after 15min inactivity |
| **Supabase** | Free | 500MB database, 1GB storage |
| **Google Gemini** | Free | 60 requests/minute |

### Workarounds for Free Tier Limitations

1. **Render sleep issue**: Use cron job or UptimeRobot to ping every 14 min
2. **Supabase storage**: Compress images, use external CDN if needed
3. **Gemini rate limit**: Implement caching for repeated questions

---

## Timeline (6 Weeks)

```mermaid
gantt
    title TGShiva MVP Development
    dateFormat  YYYY-MM-DD
    section Phase 1
    Project Setup           :a1, 2026-02-05, 2d
    Data Parsing            :a2, after a1, 3d
    Database Setup          :a3, after a2, 2d
    section Phase 2
    Backend API             :b1, after a3, 4d
    Frontend Mini App       :b2, after a3, 5d
    Bot Integration         :b3, after b1, 2d
    section Phase 3
    Admin Dashboard         :c1, after b2, 4d
    Admin Bot               :c2, after c1, 2d
    section Phase 4
    AI Agent Core           :d1, after c1, 3d
    Agent Safety & Limits   :d2, after d1, 2d
    section Phase 5
    E2E Testing             :e1, after d2, 3d
    CRM Mock                :e2, after e1, 1d
    section Phase 6
    Documentation           :f1, after e2, 2d
    Deployment              :f2, after f1, 2d
    Beta Testing            :f3, after f2, 3d
```

---

## Next Steps (Immediate Actions)

1. **Security Fix**
   - [ ] Revoke compromised bot token
   - [ ] Create new token and store securely

2. **Decision Required: Data Source**
   - Option A: Parse optoviktools.ru (need owner consent)
   - Option B: Create mock data (faster, legal)
   - **Recommendation:** Start with mock data, add real parsing later

3. **Setup Supabase**
   - [ ] Create project at supabase.com
   - [ ] Run database schema
   - [ ] Get connection credentials

4. **Telegram API Credentials**
   - [ ] Get API ID and API Hash from my.telegram.org
   - [ ] These are needed for Telethon (AI Agent)

5. **Design Discussion**
   - Открою отдельный разговор для обсуждения дизайна с референсами Pinterest

---

## Approval Checklist

- [ ] Architecture approved
- [ ] Database schema approved
- [ ] API design approved
- [ ] Free tier strategy acceptable
- [ ] Data source decision made (mock vs parse)
- [ ] Security measures acknowledged
