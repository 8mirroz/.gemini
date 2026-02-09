# Telegram Mini App Online Store Implementation Plan

The goal is to build a full-featured online store as a Telegram Mini App for "Optoviktools".

## 1. Parallel Agent Roles

### 🎨 Agent 1: Frontend (React + Vite + TS)
**Focus**: User interface, Telegram SDK integration, state management.
- [ ] **UI Refinement**: Apply Telegram theme colors and responsive design.
- [ ] **State Management**: Setup Zustand for cart and user data.
- [ ] **Catalog Features**: Product cards, search, and category navigation.
- [ ] **Cart & Checkout**: Cart page flow and integration with Telegram Payments.

### ⚙️ Agent 2: Backend (NestJS + PostgreSQL)
**Focus**: API, Database, Authentication, Scraper integration.
- [ ] **DB Schema**: Complete TypeORM entities and migrations.
- [ ] **Auth**: Implement `initData` validation for secure access.
- [ ] **Core API**: Products, Categories, and Orders endpoints.
- [ ] **Scraper API**: Endpoint for the scraper to push/update data.

### 🤖 Agent 3: Bot Integration (aiogram)
**Focus**: Telegram interactions, WebApp launching, Notifications.
- [ ] **Bot Setup**: Basic aiogram router and configuration.
- [ ] **Main Menu**: Inline buttons to launch the Mini App.
- [ ] **Business Logic**: Handling order status updates and notifications.
- [ ] **Admin Features**: Simple bot commands for basic shop management.

## 2. Shared Work & Integration
- **Scraper**: Independent module for data collection.
- **Shared Types**: Ensuring frontend and backend stay in sync.

## 3. Immediate Parallel Steps
1. **Frontend**: Initialize Zustand and refine `HomePage.tsx`.
2. **Backend**: Initialize NestJS project structure (if not fully ready).
3. **Bot**: Create basic `main.py` with polling/webhook.


## 3. Verification Plan
- [ ] Local dev: `npm run dev` (frontend) + `npm run start:dev` (backend)
- [ ] Telegram Mini App: Open in Telegram Desktop/Mobile using a tunnel (e.g., ngrok)
- [ ] Test the full flow: Browse -> Cart -> Checkout.
