# System Architecture Diagram

## High-Level Architecture

```mermaid
graph TB
    subgraph Telegram
        User[👤 Telegram User]
        Bot[🤖 Telegram Bot]
        TelegramAPI[Telegram Bot API]
    end
    
    subgraph Frontend["Frontend (Vercel)"]
        MiniApp[📱 Mini App<br/>React + TypeScript]
        TelegramSDK[Telegram WebApp SDK]
    end
    
    subgraph Backend["Backend (VPS/Cloud)"]
        API[🚀 NestJS API]
        DB[(PostgreSQL)]
        Redis[(Redis Cache)]
    end
    
    subgraph Services
        BotService[🤖 Bot Service<br/>aiogram Python]
        Scraper[🕷️ Scraper Service<br/>Playwright + Python]
    end
    
    subgraph External
        Optoviktools[🏪 optoviktools.ru]
        CDN[☁️ CDN/S3<br/>Images]
        Payments[💳 Payment Providers<br/>СБП, Яндекс, Telegram]
    end
    
    User -->|Opens Mini App| Bot
    Bot -->|Sends WebApp| TelegramAPI
    TelegramAPI -->|Loads| MiniApp
    MiniApp -->|initData validation| TelegramSDK
    MiniApp -->|API calls| API
    API -->|Read/Write| DB
    API -->|Cache| Redis
    API -->|Webhooks| BotService
    BotService -->|Send messages| TelegramAPI
    TelegramAPI -->|Delivers| User
    Scraper -->|Scrape products| Optoviktools
    Scraper -->|Upload images| CDN
    Scraper -->|Save data| DB
    MiniApp -->|Load images| CDN
    API -->|Payment request| Payments
    Payments -->|Callback| API
```

## Component Interaction Flow

```mermaid
sequenceDiagram
    participant U as User
    participant T as Telegram App
    participant M as Mini App
    participant A as Backend API
    participant D as Database
    participant B as Bot
    participant P as Payment Provider
    
    U->>T: Opens bot, clicks "Open Store"
    T->>M: Loads Mini App with initData
    M->>M: Initialize Telegram SDK
    M->>A: Validate initData
    A->>A: Verify hash signature
    A->>D: Get/Create user
    A-->>M: Return user + JWT token
    
    M->>A: GET /categories
    A->>D: Fetch categories
    D-->>A: Categories data
    A-->>M: Return categories
    
    U->>M: Browse products, add to cart
    M->>M: Update cart state (Zustand)
    M->>A: POST /cart (sync to backend)
    A->>D: Save cart item
    
    U->>M: Checkout
    M->>A: POST /orders
    A->>D: Create order
    A->>B: Send webhook: new order
    B->>T: Send confirmation to user
    A->>P: Create payment invoice
    P-->>A: Invoice URL
    A-->>M: Order created + invoice
    M->>T: Open invoice (Telegram Payments)
    
    U->>T: Pays invoice
    T->>P: Process payment
    P->>A: POST /webhooks/payment (callback)
    A->>D: Update order status = paid
    A->>B: Send webhook: payment confirmed
    B->>T: Send receipt to user
```

## Data Flow Architecture

```mermaid
graph LR
    subgraph Data Sources
        Web[optoviktools.ru]
    end
    
    subgraph Scraping Layer
        Scraper[Scraper Service]
        Queue[Task Queue]
    end
    
    subgraph Storage Layer
        S3[S3/CDN]
        PG[(PostgreSQL)]
    end
    
    subgraph API Layer
        REST[REST API]
        Cache[(Redis)]
    end
    
    subgraph Presentation
        App[Mini App]
    end
    
    Web -->|Daily scrape| Scraper
    Scraper -->|Products| Queue
    Queue -->|Process| PG
    Scraper -->|Images| S3
    PG -->|Read| REST
    REST <-->|Cache| Cache
    REST -->|JSON| App
    S3 -->|Images| App
```

## Database Schema Relationships

```mermaid
erDiagram
    CATEGORIES ||--o{ CATEGORIES : "parent_id"
    CATEGORIES ||--o{ PRODUCTS : "has many"
    PRODUCTS ||--o{ CART_ITEMS : "in cart"
    PRODUCTS ||--o{ ORDER_ITEMS : "ordered"
    PRODUCTS ||--o{ FAVORITES : "favorited by"
    USERS ||--o{ CART_ITEMS : "owns"
    USERS ||--o{ ORDERS : "places"
    USERS ||--o{ FAVORITES : "has"
    ORDERS ||--o{ ORDER_ITEMS : "contains"
    
    CATEGORIES {
        uuid id PK
        varchar name
        varchar slug
        uuid parent_id FK
        text description
        varchar image_url
        int sort_order
        boolean is_active
    }
    
    PRODUCTS {
        uuid id PK
        uuid category_id FK
        varchar name
        decimal price
        jsonb images
        jsonb attributes
        boolean is_available
        timestamp scraped_at
    }
    
    USERS {
        uuid id PK
        bigint telegram_id UK
        varchar username
        varchar first_name
        varchar phone
    }
    
    CART_ITEMS {
        uuid id PK
        uuid user_id FK
        uuid product_id FK
        int quantity
        jsonb selected_attributes
    }
    
    ORDERS {
        uuid id PK
        uuid user_id FK
        varchar order_number UK
        varchar status
        varchar payment_status
        decimal total
        text delivery_address
    }
    
    ORDER_ITEMS {
        uuid id PK
        uuid order_id FK
        uuid product_id FK
        int quantity
        decimal unit_price
    }
    
    FAVORITES {
        uuid id PK
        uuid user_id FK
        uuid product_id FK
    }
```

## Deployment Architecture

```mermaid
graph TB
    subgraph Internet
        Users[👥 Telegram Users]
    end
    
    subgraph Telegram Cloud
        TG[Telegram Servers]
    end
    
    subgraph Vercel
        FE[Frontend<br/>React Build]
        CDN1[Vercel Edge Network]
    end
    
    subgraph VPS/Cloud
        LB[Nginx<br/>Load Balancer]
        API1[NestJS API<br/>Instance 1]
        API2[NestJS API<br/>Instance 2]
        BotSvc[Bot Service<br/>aiogram]
        ScraperSvc[Scraper<br/>Cron Jobs]
    end
    
    subgraph Database
        PGDB[(PostgreSQL<br/>Managed DB)]
        RedisDB[(Redis)]
    end
    
    subgraph Storage
        S3[S3/Spaces<br/>Image CDN]
    end
    
    subgraph Monitoring
        Sentry[Sentry<br/>Error Tracking]
        Logs[Logging Service]
    end
    
    Users -->|HTTPS| TG
    TG -->|WebApp| CDN1
    CDN1 -->|Static files| FE
    FE -->|API calls| LB
    LB --> API1
    LB --> API2
    API1 --> PGDB
    API2 --> PGDB
    API1 --> RedisDB
    API2 --> RedisDB
    BotSvc --> TG
    BotSvc --> PGDB
    ScraperSvc --> PGDB
    ScraperSvc --> S3
    FE --> S3
    API1 --> Sentry
    API2 --> Sentry
    BotSvc --> Logs
```

## Security Architecture

```mermaid
graph TB
    subgraph Client
        MA[Mini App]
        TG[Telegram App]
    end
    
    subgraph Security Layer
        Auth[Auth Middleware]
        Valid[initData Validator]
        RateLimit[Rate Limiter]
        CORS[CORS Policy]
    end
    
    subgraph Application
        API[API Endpoints]
        BL[Business Logic]
    end
    
    subgraph Data
        DB[(Database)]
    end
    
    MA -->|initData + hash| Auth
    Auth -->|Verify signature| Valid
    Valid -->|Telegram user ID| RateLimit
    RateLimit -->|Check limits| CORS
    CORS -->|Allowed origin| API
    API --> BL
    BL --> DB
    
    Valid -.->|Invalid hash| Reject[❌ 401 Unauthorized]
    RateLimit -.->|Too many requests| Reject2[❌ 429 Too Many Requests]
    CORS -.->|Invalid origin| Reject3[❌ 403 Forbidden]
```

## Payment Flow Architecture

```mermaid
sequenceDiagram
    participant U as User
    participant M as Mini App
    participant A as API
    participant B as Bot
    participant TP as Telegram Payments
    participant YK as YooKassa (СБП)
    
    rect rgb(200, 220, 240)
        Note over U,YK: Telegram Payments Flow
        U->>M: Click "Pay with Telegram"
        M->>A: POST /orders (payment_method: telegram)
        A->>TP: Create invoice
        TP-->>A: Invoice URL
        A-->>M: Return invoice
        M->>M: WebApp.openInvoice(url)
        U->>TP: Complete payment
        TP->>A: Payment webhook
        A->>B: Notify order paid
        B->>U: Send receipt
    end
    
    rect rgb(240, 220, 200)
        Note over U,YK: СБП Flow (via YooKassa)
        U->>M: Click "Pay with СБП"
        M->>A: POST /orders (payment_method: sbp)
        A->>YK: Create payment
        YK-->>A: Payment URL
        A-->>M: Return URL
        M->>M: WebApp.openLink(url)
        U->>YK: Scan QR, pay in bank app
        YK->>A: Payment webhook
        A->>B: Notify order paid
        B->>U: Send receipt
    end
```

---

## Technology Stack Summary

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18 + TypeScript | UI framework |
| | Vite 5 | Build tool |
| | TailwindCSS | Styling |
| | Zustand | State management |
| | @twa-dev/sdk | Telegram integration |
| **Backend** | NestJS 10 | API framework |
| | TypeORM | Database ORM |
| | PostgreSQL 15 | Primary database |
| | Redis | Caching layer |
| **Bot** | Python 3.12+ | Runtime |
| | aiogram 3.x | Telegram bot framework |
| **Scraper** | Playwright | Browser automation |
| | BeautifulSoup4 | HTML parsing |
| | APScheduler | Task scheduling |
| **Storage** | S3/Spaces | Image CDN |
| **Deployment** | Vercel | Frontend hosting |
| | Docker | Containerization |
| | Nginx | Reverse proxy |
| **Monitoring** | Sentry | Error tracking |
| | Uptime Robot | Uptime monitoring |

---

## Key Features

### ✅ Core Features
- 📱 Telegram Mini App interface
- 🗂️ Category-based product catalog
- 🔍 Product search and filtering
- 🛒 Shopping cart management
- 💳 Multiple payment methods
- 📦 Order tracking
- 🤖 Telegram bot notifications

### ✨ Advanced Features  
- ⭐ Favorites/wishlist
- 🔔 Push notifications
- 📊 Order history
- 👤 User profile
- 🎨 Telegram theme integration
- 🌐 Multi-language support (optional)
- 📈 Analytics integration

### 🔒 Security Features
- 🔐 Telegram initData validation
- 🚦 Rate limiting
- 🛡️ Input validation
- 🔑 JWT authentication
- 📝 Secure payment handling
- 🚫 CORS protection

---

## Performance Targets

- ⚡ **Page Load Time**: < 2 seconds
- 📊 **Lighthouse Score**: > 90
- 🖼️ **Image Optimization**: WebP format, lazy loading
- 📦 **Bundle Size**: < 500 KB (initial load)
- 🔄 **API Response Time**: < 200ms (cached), < 500ms (uncached)
- 💾 **Database Query Time**: < 100ms
- 🚀 **Time to Interactive**: < 3 seconds

---

## Scalability Considerations

1. **Horizontal Scaling**
   - Multiple API instances behind load balancer
   - Stateless API design
   - Session storage in Redis

2. **Database Optimization**
   - Proper indexing on frequently queried fields
   - Connection pooling
   - Read replicas for heavy read operations

3. **Caching Strategy**
   - Redis for API responses
   - CDN for static assets and images
   - Browser caching for product images

4. **Async Processing**
   - Order processing in background jobs
   - Email/notification queue
   - Scraping tasks in separate service

---

## Future Enhancements

- 🎁 Promo codes and discounts
- 📱 Progressive Web App (PWA)
- 🔄 Real-time inventory updates
- 📊 Admin dashboard
- 📧 Email notifications
- 💬 Customer support chat
- 📱 Mobile app (React Native)
- 🌍 International shipping
- 🏪 Multi-vendor support
- 🤖 AI-powered product recommendations
