# Оптимизация Antigravity Rules и Token Cost

## Краткое описание
Оптимизация системы rules и skills для Google Antigravity с целью повышения эффективности и снижения стоимости токенов разработки. Интеграция с Google AI Studio для максимального использования лимитов Google AI Pro.

---

## User Review Required

> [!IMPORTANT]
> API ключи в `mcp_config.json` хранятся в открытом виде. Рекомендуется переместить их в переменные окружения.

> [!WARNING]
> Текущий `global_rules.md` (484 строки) превышает рекомендуемый лимит 500 строк для Antigravity. Необходима модуляризация.

---

## Анализ текущего состояния

### Конфигурации
| Файл | Строки | Рекомендация |
|------|--------|--------------|
| `GEMINI.md` | 189 | ✅ В пределах нормы |
| `global_rules.md` (Windsurf) | 484 | ⚠️ Близко к лимиту (max 500) |

### MCP Серверы (21 шт.)
**Активные:** Context7, deepseek, filesystem, gemini, git, mcp-playwright, sequential-thinking, supabase-mcp-server, ton-api, vercel, vision-mcp, web-reader, web-search-prime, zread, @21st-dev/magic, github-mcp-server

**Отключенные:** GitKraken, linear-mcp-server, unrealMCP

---

## Proposed Changes

### Компонент 1: Модуляризация Rules

#### [MODIFY] [GEMINI.md](file:///Users/user/.gemini/GEMINI.md)
Обновить структуру согласно Antigravity best practices:
- Применить **Three-Tier System** (Always Do / Ask First / Never)
- Сократить до атомарных правил
- Добавить примеры и ссылки на внешние файлы

---

### Компонент 2: Оптимизация Token Usage

#### [NEW] [token_optimization.md](file:///Users/user/.gemini/token_optimization.md)
Стратегии экономии токенов:
```markdown
## Token Saving Strategies

### 1. Prompt Compression (~30% экономия)
- System prompts < 200 tokens
- Удаление filler words и избыточного контекста
- JSON вместо natural language для структурированных данных

### 2. Caching (~40% экономия)
- Semantic caching для повторяющихся запросов
- Pre-generate ответов на FAQ

### 3. Batching (~25% экономия)  
- Объединение связанных запросов
- Минимизация overhead от system prompts

### 4. Model Selection
- Gemini 2.0 Flash для быстрых задач
- Gemini 2.0 Pro для long-context сессий
```

---

### Компонент 3: AI Studio Integration

#### [NEW] [.agent/workflows/ai-studio-integration.md](file:///Users/user/.gemini/.agent/workflows/ai-studio-integration.md)
Workflow для интеграции Google AI Studio:
```markdown
# AI Studio Integration Workflow

## 1. Setup Gemini MCP Server
- Уже настроен в mcp_config.json
- API Key: AIzaSyCjFT_S5UUuL-pPrWn73zeCZQv8wOYy3A0

## 2. Token Monitoring
- Использовать Gemini API для запроса remaining context capacity
- Отслеживать usage в AI Studio dashboard

## 3. Cost Optimization Mode
- Автоматическое переключение на Flash для простых задач
- Pro для сложных multi-step reasoning
```

---

### Компонент 4: Реструктуризация Rules

#### [NEW] [.gemini/rules/](file:///Users/user/.gemini/rules/)
Модульная структура правил:
```
.gemini/rules/
├── core-principles.md      (~100 строк)
├── engineering-standards.md (~100 строк)
├── ui-ux-orchestrator.md   (~80 строк)
├── multi-agent.md          (~60 строк)
├── accessibility.md        (~50 строк)
└── token-optimization.md   (~40 строк)
```

Каждый модуль < 100 строк. Общий импорт через GEMINI.md.

---

### Компонент 5: Security Hardening

#### [MODIFY] [mcp_config.json](file:///Users/user/.codeium/windsurf/mcp_config.json)
Переместить API ключи в переменные окружения:
```json
{
  "gemini": {
    "args": ["--api-key", "${GEMINI_API_KEY}"],
    "env": {"GEMINI_API_KEY": "${GEMINI_API_KEY}"}
  }
}
```

#### [NEW] [.env.example](file:///Users/user/.gemini/.env.example)
Шаблон переменных окружения:
```bash
GEMINI_API_KEY=your_key_here
CONTEXT7_API_KEY=your_key_here
DEEPSEEK_API_KEY=your_key_here
SUPABASE_ACCESS_TOKEN=your_key_here
```

---

### Компонент 6: DeepSeek Router Integration

#### [MODIFY] deepseek MCP config
Использовать DeepSeek для:
- Рутинных задач (code completion, simple edits)
- Переадресации дешевых операций

Экономия: ~60% на simple tasks vs Gemini Pro

---

## Token Cost Optimization Summary

| Стратегия | Ожидаемая экономия |
|-----------|-------------------|
| Prompt Compression | ~30% |
| Caching | ~40% |
| Batching | ~25% |
| DeepSeek Router | ~60% (simple tasks) |
| Model Selection | ~35% |
| **Итого (комбинированно)** | **~50-70%** |

---

## Verification Plan

### Automated Tests
```bash
# Проверка структуры rules
find .gemini/rules -name "*.md" | xargs wc -l

# Валидация JSON конфигов
jq '.' mcp_config.json

# Тест MCP подключений
/mcp status
```

### Manual Verification
1. Проверить работу Gemini MCP после изменения env vars
2. Тестировать token usage в AI Studio dashboard
3. Сравнить стоимость до/после оптимизации

---

## Рекомендации по дополнительным интеграциям

### 1. Google AI Studio (aistudio.google.com)
- Monitoring token usage в реальном времени
- A/B тестирование prompts для оптимизации
- Fine-tuning для специфических задач проекта

### 2. Cloud Run MCP Server
- Деплой custom MCP серверов
- Serverless scaling
- Интеграция с Google Cloud

### 3. Context7 + Gemini Router
- Context7 для documentation lookup
- Gemini для complex reasoning
- DeepSeek для code generation

---

## Next Steps

1. [ ] Создать модульную структуру rules в `.gemini/rules/`
2. [ ] Переместить API ключи в переменные окружения
3. [ ] Обновить GEMINI.md на Three-Tier System
4. [ ] Настроить DeepSeek router для дешевых задач
5. [ ] Добавить token monitoring workflow
6. [ ] Тестирование и валидация экономии
