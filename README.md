# 🚀 Antigravity — Universal AI Agent System Engine

> Мультиагентная система оркестрации ИИ-моделей с умной маршрутизацией, мониторингом затрат и экосистемой из 20+ моделей.

## Быстрый старт

```bash
# 1. Настройка окружения
bash antigravity.sh setup

# 2. Запуск CLI
bash antigravity.sh --help

# 3. Запуск тестов
python3 -m pytest tests/ -v
```

## Структура проекта

```
.gemini/
├── agents/          # Python-агенты (orchestrator, router, auditor)
├── antigravity/     # Ядро: Neo-алгоритм, MCP, toolkit
│   ├── neo/         # Conductor, router, agents, integrations
│   ├── mcp_config.json
│   └── toolkit/     # MCP-сервер, бинарники
├── cli/             # CLI-интерфейс (main.py)
├── config/          # Конфигурация моделей (free_models.json)
├── utils/           # Утилиты: ralph_loop, quality_gates, router
├── monitoring/      # Мониторинг стоимости
│
├── rules/           # Правила агента (SOLID, security, a11y)
├── skills/          # Навыки (design, superpowers, telegram)
├── tests/           # Все тесты
├── docs/            # Документация и справочники
├── specs/           # Шаблоны спецификаций
├── assets/          # Медиа-файлы
│
├── .agent/          # Workflows и hooks
├── GEMINI.md        # Конфигурация агента
├── antigravity.sh   # CLI-лаунчер
└── .env             # Секреты (gitignored)
```

## Архитектура

- **Hexagonal / Clean Architecture** — агенты, утилиты и конфигурация изолированы
- **Neo Algorithm** — умная маршрутизация запросов по 20+ моделям
- **Three-Tier Actions** — система разрешений (Always / Ask / Never)
- **Eco Modes** — 3 режима: Standard, Eco1 (Hybrid), Eco2 (Free)

## Тестирование

```bash
python3 -m pytest tests/ -v          # Unit-тесты
python3 -m pytest tests/ -k "free"   # Только тесты моделей
```

## Лицензия

Private / Internal Use Only
