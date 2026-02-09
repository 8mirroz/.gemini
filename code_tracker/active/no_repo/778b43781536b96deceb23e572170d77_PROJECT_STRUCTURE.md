�&# Структура Проектов

## 📁 Организация

```
/Volumes/Macintosh HD - Data/IDE/
│
├── PRJ/                          # 🌍 Глобальные Настройки
│   ├── .agent/
│   │   ├── rules/                # Общие правила разработки
│   │   │   └── core-principles.md
│   │   └── skills/               # Общие навыки (будущее)
│   ├── design/                   # Визуальные гайдлайны
│   │   ├── visual-guidelines.md
│   │   └── pinterest-refs.md
│   └── mcp-config/               # Глобальные MCP серверы
│
├── TGShiva/                      # 🛡️ Платформа TGShiva (Продукт)
│   ├── .agent/
│   │   ├── rules/                # Правила платформы TGShiva
│   │   │   ├── telegram-specific.md
│   │   │   ├── telegram-app.md
│   │   │   └── telegram-app-mcp.md
│   │   └── skills/               # Навыки платформы (Userbot, AI Agent, etc.)
│   │       ├── telegram-bot_SKILL.md
│   │       ├── telegram-parsing_SKILL.md
│   │       ├── human-simulation_SKILL.md
│   │       ├── userbot-orchestration_SKILL.md
│   │       ├── e-commerce_SKILL.md
│   │       ├── payment-integration_SKILL.md
│   │       └── testing-and-debugging_SKILL.md
│   ├── core/                     # Стандартные модули платформы (Backend/Bot)
│   ├── admin/                    # Глобальные интерфейсы управления
│   └── test-env/                 # Тестовая обвязка платформы
│
└── NERSS/                        # 🚀 Первый тестовый проект (на базе TGShiva)
    ├── frontend/                 # Mini App (Инстанс для OptovikTools)
    ├── backend/                  # API (Инстанс)
    ├── bot/                      # Бот (Инстанс)
    ├── agent/                    # AI Агент (Инстанс)
    ├── data/                     # Контент и товары проекта NERSS
    ├── scripts/                  # Скрипты инстанса
    ├── .env                      # Конфигурация NERSS
    └── README.md
```

---

## 🎯 Назначение Папок

### PRJ - Глобальный Уровень
**Для чего:** Правила и настройки, применимые ко ВСЕМ проектам
- Принципы разработки
- Визуальные гайдлайны
- Оптимизация токенов
- Мульти-агентные паттерны

### TGapp - Telegram Специализация
**Для чего:** Всё что связано с разработкой для Telegram
- Telegram-специфичные правила
- Skills для ботов, парсинга, userbot
- Тестовые данные для Telegram
- Референсы по Telegram API

### NERSS - Конкретный Проект
**Для чего:** Код и конфигурация тестового проекта TGShiva
- Исходный код (frontend, backend, bot, agent)
- Конфигурация (.env)
- Данные проекта
- Документация проекта

---

## 🔄 Иерархия Применения Правил

1. **PRJ** - базовые правила для всех
2. **TGapp** - дополняют PRJ для Telegram
3. **NERSS** - специфика конкретного проекта

Правила применяются каскадно: PRJ → TGapp → NERSS

---

## 📝 Как Работать

### Новый Проект
1. Создать папку на уровне NERSS
2. Использовать правила из PRJ
3. Если Telegram - использовать TGapp
4. Добавить специфику проекта

### Обновление Правил
- **Глобальные изменения** → PRJ
- **Telegram изменения** → TGapp
- **Проектные изменения** → папка проекта

---

## 🛠️ MCP Серверы

### Глобальные (PRJ)
- context7
- sequential-thinking
- filesystem
- git

### Telegram (TGapp)
- mcp-playwright (тестирование)
- supabase-mcp-server
- magic-21st (UI компоненты)

---

## 📚 Документация

- [Глобальные Принципы](PRJ/.agent/rules/core-principles.md)
- [Визуальные Гайдлайны](PRJ/design/visual-guidelines.md)
- [Telegram Правила](TGapp/.agent/rules/telegram-specific.md)
- [NERSS README](NERSS/README.md)
�&2Bfile:///Volumes/Macintosh%20HD%20-%20Data/IDE/PROJECT_STRUCTURE.md