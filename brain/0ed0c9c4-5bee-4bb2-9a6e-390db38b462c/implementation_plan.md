# MCP Infrastructure & Skills System Implementation (FINAL)

Этот проект устанавливает надежную и модульную среду для разработки приложений Telegram (Mini Apps и автоматизация).

## 🚀 Overview
Система разделена на глобальные настройки (`~/.gemini/`) и проектные настройки (`.agent/`).

## Architecture Implementation

### 1. Global Infrastructure (`~/.gemini/`)
- **[settings.json](file:///Users/user/.gemini/settings.json):** Общие настройки моделей, безопасности и телеметрии.
- **Rules:** Валидация JSON схем и общие политики безопасности.
- **Lifecycle Hooks:** `BeforeAgent.js` (валидация перед запуском) и `AfterAgent.js` (телеметрия и чекпоинты).
- **Versioning:** `.gemini-version` (v3.0.0) и `CHANGELOG.md`.

### 2. Project Infrastructure (`/TGapp/.agent/`)
- **[.agent/config.json](file:///Volumes/Macintosh HD - Data/IDE/TGapp/.agent/config.json):** Специфичные для Telegram параметры и флаги функций.
- **[.agent/mcp-servers.json](file:///Volumes/Macintosh HD - Data/IDE/TGapp/.agent/mcp-servers.json):** Проектные серверы (Telegram Bot, TON API, Avito Parser).
- **[.agent/schemas/](file:///Volumes/Macintosh HD - Data/IDE/TGapp/.agent/schemas/):** Схемы для e-com и автоматизации userbot-задач.

### 3. Context Hierarchy & Memory
- **`context/project-context.md`:** Технический стек и цели проекта.
- **`context/code-conventions.md`:** Стандарты разработки (React, FastAPI, aiogram).
- **`context/telegram-domain.md`:** Глоссарий терминов Mini App.
- **`context/automation-platform.md`:** Архитектура Invisible AI агентов.
- **`context/human-simulation.md`:** Психолингвистика и паттерны имитации человека.
- **`context/memory/visual/`:** Посадочное место для Pinterest-интеграции.

---

## Skills Library

### UI & E-commerce
- **`ui-design_SKILL.md`:** Темы Telegram, haptic feedback.
- **`e-commerce_SKILL.md`:** Каталог, корзина, чекаут.
- **`payment-integration_SKILL.md`:** Telegram Stars, TON Connect.

### Automation & Userbots
- **`automation-platform_SKILL.md`:** Многоагентные системы, оркестрация.
- **`userbot-orchestration_SKILL.md`:** Управление сессиями MTProto.
- **`telegram-parsing_SKILL.md`:** Парсинг данных через Telethon/Pyrogram.
- **`human-simulation_SKILL.md`:** Техники имитации поведения человека.

### Dev & Ops
- **`testing-and-debugging_SKILL.md`:** Тоннелирование, моки и отладка в WebView.

---

## Roadmap: Visual Intelligence
- [ ] **Pinterest Visual Intelligence:** API интеграция для автоматического подбора стилей на основе досок вдохновения.
