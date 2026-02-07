# Telegram E-commerce Mini App - Project Context

## Project Overview

**Name:** TG e-com  
**Type:** Telegram Mini App (TMA)  
**Domain:** E-commerce platform for physical goods  
**Target Market:** CIS region (Russia, Kazakhstan, Belarus)

---

## Technology Stack

### Frontend
- **Framework:** React 18+ with TypeScript
- **Build Tool:** Vite
- **State Management:** React Query + Zustand
- **Styling:** CSS Modules + Telegram theme variables
- **SDK:** Telegram WebApp SDK (@twa-dev/sdk)

### Backend
- **Framework:** FastAPI (Python 3.12+)
- **Bot:** aiogram 3.x
- **Database:** PostgreSQL + Redis (caching)
- **ORM:** SQLAlchemy (async)
- **Validation:** Pydantic v2

### Infrastructure
- **Frontend Hosting:** Vercel
- **Backend Hosting:** Railway / VPS
- **Database:** Supabase (PostgreSQL)
- **CDN:** Cloudflare (images)

---

## Core Features

1. **Product Catalog**
   - Infinite scroll pagination
   - Category filtering
   - Search functionality
   - Image optimization (WebP)

2. **Shopping Cart**
   - LocalStorage persistence
   - Real-time sync with backend
   - Quantity management
   - Price calculations

3. **Checkout Flow**
   - Address form validation
   - Payment method selection
   - Order confirmation

4. **Payment Integration**
   - Telegram Stars (digital goods)
   - TON Connect (cryptocurrency)
   - Traditional payment providers (future)

5. **Telegram Bot**
   - Order notifications
   - Customer support
   - Promotional messages

---

## Performance Targets

> From NotebookLM "TG e-com" knowledge base

- **API Latency:** < 100ms
- **UI Load Time:** < 2 seconds
- **Frame Rate:** 60 FPS for animations
- **Bundle Size:** < 500KB (gzipped)

---

## Security Requirements

1. **initData Validation:** HMAC-SHA256 verification on every request
2. **API Authentication:** JWT tokens with 24h expiration
3. **Rate Limiting:** 100 requests/minute per user
4. **Input Sanitization:** All user inputs validated with Pydantic
5. **CORS:** Restricted to `https://t.me` origin

---

## Development Workflow

1. **Local Development:**
   ```bash
   # Frontend
   cd frontend && npm run dev
   
   # Backend
   cd backend && uvicorn main:app --reload
   
   # Bot
   cd bot && python main.py
   ```

2. **Testing:**
   - Frontend: Cypress E2E + Jest unit tests
   - Backend: pytest (coverage > 80%)
   - Bot: aiogram testing framework

3. **Deployment:**
   - Frontend: `git push` → Vercel auto-deploy
   - Backend: Docker → Railway
   - Bot: systemd service on VPS

---

## Key Conventions

See [code-conventions.md](file:///Users/user/.gemini/context/code-conventions.md) for detailed standards.

---

## Domain Terminology

See [telegram-domain.md](file:///Users/user/.gemini/context/telegram-domain.md) for TMA-specific terms.

---

## External Resources

- [NotebookLM Knowledge Base](https://notebooklm.google.com/notebook/ccbf54aa-a270-4c2c-902d-4e2e40b90894) (40 sources)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Telegram WebApp SDK](https://core.telegram.org/bots/webapps)
- [TON Documentation](https://docs.ton.org/)
