# 🔍 Статус AI Моделей и Агентов в Системе Antigravity

**Дата проверки**: 8 февраля 2026, 22:51  
**Метод**: Прямые API-запросы к провайдерам

---

## ✅ Работающие Модели

### 1. **Perplexity Sonar Pro** 
- **Статус**: ✅ **РАБОТАЕТ**
- **API**: `https://api.perplexity.ai/chat/completions`
- **Модель**: `sonar-pro`
- **Ключ**: Действителен
- **Использование**: Исследование, поиск, глубокий анализ
- **Стоимость последнего запроса**: $0.00995
- **Интеграция**: 
  - `mcp_perplexity_perplexity_research`
  - `mcp_perplexity_perplexity_search`
  - Workflow: `/research-and-validate`

---

## ❌ Неработающие Модели (Quota/Auth Issues)

### 2. **Google Gemini 2.0 Flash**
- **Статус**: ❌ **QUOTA EXCEEDED** (429)
- **Ошибка**: `RESOURCE_EXHAUSTED` - Free tier limit reached
- **Лимит**: 0 токенов / 0 запросов
- **Рекомендация**: Подождать 10+ секунд или приобрести платный план
- **Интеграция**: `utils/router.py` (Primary), `agents/base.py`

### 3. **OpenAI GPT-4o-mini**
- **Статус**: ❌ **QUOTA EXCEEDED** (429)
- **Ошибка**: `insufficient_quota`
- **Рекомендация**: Проверить биллинг на platform.openai.com
- **Интеграция**: `utils/router.py` (Fallback 3)

### 4. **Zhipu AI (GLM-4-Flash)**
- **Статус**: ❌ **INVALID AUTH** (401)
- **Ошибка**: "令牌已过期或验证不正确" (Token expired or invalid)
- **Рекомендация**: Обновить `ZHIPU_API_KEY` в `.env`
- **Интеграция**: `utils/router.py` (Fallback 2), `agents/specialized.py`

### 5. **OpenRouter (Free Models)**
- **Статус**: ❌ **NO CREDITS** (402)
- **Ошибка**: "Insufficient credits. This account never purchased credits"
- **Проверенные модели**:
  - `deepseek/deepseek-v3:free` - Invalid model ID (400)
  - `google/gemini-2.0-flash-exp:free` - No endpoints (404)
  - `qwen/qwen-2.5-coder-32b-instruct` - No credits (402)
- **Рекомендация**: Пополнить баланс на openrouter.ai/settings/credits
- **Интеграция**: `utils/router.py` (Fallback 1)

### 6. **Kimi 2.5 / OpenCode**
- **Статус**: ❌ **INVALID AUTH** (401)
- **Ошибка**: "Invalid Authentication"
- **Проверено**:
  - OpenCode API: `https://api.opencode.ai/v1`
  - Moonshot API: `https://api.moonshot.cn/v1`
- **Рекомендация**: Обновить `OPENCODE_API_KEY` и `MOONSHOT_API_KEY`
- **Интеграция**: 
  - `kimi` CLI (`~/.kimi/config.toml`)
  - `opencode` CLI
  - `utils/router.py`
  - `agents/specialized.py` (KimiAgent, OpenCodeAgent)

---

## 🛠️ Работающие Агенты

### ConsiliumAgent (Board of Agents)
- **Файл**: `agents/consilium.py`
- **Статус**: ⚠️ **ЧАСТИЧНО РАБОТАЕТ**
- **Зависимости**: 
  - Router (использует Perplexity как единственный доступный провайдер)
  - KimiAgent (не работает из-за auth)
- **Функционал**: Параллельное выполнение задач несколькими моделями с последующим слиянием решений

### Orchestrator (Главный Оркестратор)
- **Файл**: `agents/orchestrator.py`
- **Статус**: ✅ **РАБОТАЕТ** (с ограничениями)
- **Доступные режимы**:
  - `swarm` - Consilium (через Perplexity)
  - `consilium` - Board of Agents (через Perplexity)
- **Недоступные режимы**:
  - `ui` - KimiAgent (auth failed)
  - `agentic` - OpenCodeAgent (auth failed)

### MultiModelRouter
- **Файл**: `utils/router.py`
- **Статус**: ✅ **РАБОТАЕТ** (только Perplexity)
- **Fallback Chain**:
  1. Gemini ❌ (quota)
  2. OpenCode ❌ (auth)
  3. OpenRouter ❌ (no credits)
  4. Zhipu ❌ (auth)
  5. OpenAI ❌ (quota)
  6. **Perplexity** ✅ (единственный работающий)

---

## 📊 Итоговая Статистика

| Провайдер | Статус | Причина | Приоритет Исправления |
|-----------|--------|---------|----------------------|
| **Perplexity** | ✅ Работает | - | - |
| Gemini | ❌ Quota | Free tier exhausted | Средний (подождать или купить) |
| OpenAI | ❌ Quota | Insufficient credits | Средний (пополнить баланс) |
| OpenRouter | ❌ No Credits | Never purchased | Низкий (есть Perplexity) |
| Zhipu | ❌ Auth | Token expired | Низкий |
| Kimi/OpenCode | ❌ Auth | Invalid key | **Высокий** (критичен для UI) |

---

## 🚀 Рекомендации

### Немедленные Действия
1. **Обновить ключи Kimi/OpenCode** в `.env` для восстановления UI-генерации
2. **Проверить биллинг OpenAI** для восстановления GPT-4o-mini

### Долгосрочные
1. Настроить мониторинг квот через `/ai-studio-integration` workflow
2. Добавить автоматическую ротацию ключей при 429 ошибках
3. Рассмотреть переход на платный Gemini для стабильности

---

**Текущая Работоспособность Системы**: 🟡 **Частичная** (1 из 6 провайдеров)  
**Критичные Сервисы**: ✅ Исследование (Perplexity), ❌ UI-генерация (Kimi), ❌ Код-генерация (все)
