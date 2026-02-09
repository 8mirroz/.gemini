# Оптимизация Antigravity Rules - Task List

## Phase 1: Анализ и подготовка
- [x] Изучить текущие конфиги (GEMINI.md, global_rules.md, mcp_config.json)
- [x] Исследовать best practices Antigravity 2026
- [x] Провести поиск по token optimization strategies
- [x] Создать implementation plan

## Phase 2: Модуляризация Rules
- [x] Создать директорию `.gemini/rules/`
- [x] Разбить global_rules.md на модули:
  - [x] core-principles.md (62 строки)
    - [x] Добавить проверку системного времени (NEW)
  - [x] engineering-standards.md (61 строка)
  - [x] ui-ux-orchestrator.md (60 строк)
  - [x] multi-agent.md (46 строк)
  - [x] accessibility.md (32 строки)
  - [x] token-optimization.md (30 строк)
- [x] Обновить GEMINI.md для импорта модулей

## Phase 3: Security Hardening
- [x] Создать .env.example с шаблоном переменных
- [ ] Мигрировать API ключи из mcp_config.json в env vars:
  - [ ] GEMINI_API_KEY
  - [ ] CONTEXT7_API_KEY
  - [ ] SUPABASE_ACCESS_TOKEN
  - [ ] TON_API_KEY
  - [ ] GITHUB_PAT
- [ ] Обновить mcp_config.json для использования env vars

## Phase 4: DeepSeek Integration
- [x] Настроить routing (workflow создан)
- [x] **PAUSED**: DeepSeek API instability detected
- [x] Настроить fallback на Gemini Flash

## Phase 5: Token Monitoring & Optimization
- [x] Добавить workflow для AI Studio integration
- [x] Настроить token usage monitoring (workflow создан)
- [x] Внедрить prompt compression strategies (документировано)

## Phase 6: Verification
- [x] Проверить структуру rules (wc -l)
- [ ] Валидировать JSON конфиги
- [ ] Тестировать MCP подключения
- [ ] Документировать результаты в walkthrough.md
