# Руководство по Использованию Бесплатных AI Моделей

**Дата**: 8 февраля 2026  
**Версия**: 1.0

---

## 🎯 Обзор

Система Antigravity теперь поддерживает **30+ бесплатных AI моделей** через OpenRouter и OpenCode с автоматическим обновлением каждые 24 часа.

### Основные Возможности

- ✅ **30+ бесплатных моделей** (DeepSeek R1, Qwen3 Coder 480B, Llama 3.3, Gemma 3, и др.)
- ✅ **Автоматическое обновление** через Perplexity каждые 24 часа
- ✅ **Умный роутинг** по типу задачи (coding/reasoning/agentic/creative)
- ✅ **Fallback логика** при недоступности модели

---

## 📋 Регистрация

### 1. OpenRouter (Обязательно)

OpenRouter предоставляет доступ к 30+ бесплатным моделям с лимитом **50 запросов/день**.

**Шаги регистрации**:

1. Перейдите на https://openrouter.ai/
2. Нажмите "Sign Up" (регистрация через Google/GitHub)
3. После входа перейдите в Settings → API Keys
4. Создайте новый API key
5. Скопируйте ключ и добавьте в `.env`:
   ```bash
   OPENROUTER_API_KEY=sk-or-v1-ваш-ключ-здесь
   ```

> [!IMPORTANT]
> **Бесплатный лимит**: 50 запросов/день. Для большего количества запросов необходимо пополнить баланс.

### 2. OpenCode (Опционально)

OpenCode предоставляет бесплатный доступ к Kimi K2.5, GLM 4.7, MiniMax M2.1.

**Шаги регистрации**:

1. Перейдите на https://opencode.ai/
2. Зарегистрируйтесь и войдите
3. Перейдите в Settings → API
4. Создайте API key
5. Добавьте в `.env`:
   ```bash
   OPENCODE_API_KEY=sk-ваш-ключ-здесь
   ```

> [!NOTE]
> OpenCode предоставляет бесплатный доступ на ограниченное время для сбора обратной связи.

---

## 🚀 Использование

### Автоматический Выбор Модели

Система автоматически выбирает оптимальную бесплатную модель на основе типа задачи:

```bash
# Coding задачи → Qwen3 Coder 480B, Pony Alpha
codex generate "create a REST API with FastAPI"

# Reasoning задачи → DeepSeek R1, Step 3.5 Flash
codex generate "solve this complex algorithm problem"

# Agentic задачи → NVIDIA Nemotron, GLM 4.5 Air
codex generate "create an autonomous agent for data extraction"

# Creative задачи → Trinity Large, Hermes 3
codex generate "write a creative story about AI"
```

### Ручной Выбор Модели

Для использования конкретной модели через Python API:

```python
from utils.router import MultiModelRouter

router = MultiModelRouter()

# Coding задача
response = await router.generate(
    "implement binary search in Python",
    system_prompt="You are a coding expert"
)
```

---

## 🔄 Автоматическое Обновление

### Как Это Работает

1. **Каждые 24 часа** (в 03:00 UTC) система запускает `model_discovery.py`
2. **Perplexity API** ищет актуальные бесплатные модели OpenRouter
3. **Валидация** проверяет доступность моделей через API
4. **Обновление** `config/free_models.json` с новыми моделями

### Запуск Вручную

```bash
# Однократное обновление (для тестирования)
python3 /Users/user/.gemini/utils/model_discovery.py --test

# Запуск cron-планировщика
python3 /Users/user/.gemini/utils/model_updater_cron.py
```

### Логи

Логи автообновления сохраняются в:
```
/Users/user/.gemini/config/model_discovery.log
```

---

## 📊 Доступные Модели

### Coding (Генерация Кода)

| Модель | Параметры | Особенности |
|--------|-----------|-------------|
| `qwen/qwen3-coder-480b-a35b:free` | 480B MoE | 65.7% LiveCodeBench |
| `pony-alpha:free` | - | Coding, agentic workflows (NEW) |
| `openai/gpt-oss-120b:free` | 117B MoE | High-reasoning tasks |

### Reasoning (Рассуждения)

| Модель | Параметры | Особенности |
|--------|-----------|-------------|
| `deepseek/deepseek-r1-0528:free` | - | Comparable to OpenAI o1 |
| `tng/deepseek-r1t2-chimera:free` | - | Fast reasoning |
| `stepfun/step-3.5-flash:free` | MoE | Long context reasoning |

### General (Общие Задачи)

| Модель | Параметры | Особенности |
|--------|-----------|-------------|
| `meta-llama/llama-3.3-70b-instruct:free` | 70B | Multilingual dialogue |
| `google/gemma-3-27b:free` | 27B | Multimodal (vision + text) |
| `mistralai/mistral-small-3.1-24b:free` | 24B | Multimodal reasoning |

### Agentic (Агентные Системы)

| Модель | Параметры | Особенности |
|--------|-----------|-------------|
| `nvidia/nemotron-3-nano-30b-a3b:free` | 30B MoE | Specialized agentic AI |
| `z.ai/glm-4.5-air:free` | - | Agent-centric applications |
| `liquidai/lfm2.5-1.2b-instruct:free` | 1.2B | Fast on-device AI |

Полный список: `/Users/user/.gemini/config/free_models.json`

---

## 🧪 Тестирование

### Проверка Доступности Моделей

```bash
# Запуск всех тестов
python3 -m pytest /Users/user/.gemini/tests/test_free_models.py -v

# Проверка конкретной категории
python3 -m pytest /Users/user/.gemini/tests/test_free_models.py::TestFreeModels::test_coding_model_availability -v
```

### Тест Model Discovery

```bash
python3 -m pytest /Users/user/.gemini/tests/test_model_discovery.py -v
```

---

## ⚠️ Ограничения

### OpenRouter Free Tier

- **Лимит**: 50 запросов/день
- **Ошибка при превышении**: HTTP 402 (No credits)
- **Решение**: Пополнить баланс на https://openrouter.ai/settings/credits

### Fallback Логика

При недоступности модели система автоматически переключается на следующую:

1. Gemini 2.0 Flash (Primary)
2. OpenCode (Kimi 2.5)
3. **OpenRouter Free Models** ← Новый fallback
4. Zhipu GLM-4
5. OpenAI GPT-4o-mini

---

## 🔧 Troubleshooting

### Ошибка "No credits"

```
⚠️ OpenRouter qwen/qwen3-coder-480b-a35b:free failed: 402
```

**Решение**: Зарегистрируйтесь на OpenRouter и получите бесплатный лимит 50 запросов/день.

### Ошибка "Model not found"

```
⚠️ OpenRouter deepseek/deepseek-v3:free failed: 404
```

**Решение**: Модель больше не доступна. Запустите автообновление:
```bash
python3 /Users/user/.gemini/utils/model_discovery.py --test
```

### Perplexity API Ошибка

```
❌ Discovery failed: Network error
```

**Решение**: Проверьте `PERPLEXITY_API_KEY` в `.env` и прокси настройки.

---

## 📚 Дополнительные Ресурсы

- [OpenRouter Models](https://openrouter.ai/models)
- [OpenCode Documentation](https://opencode.ai/docs)
- [Perplexity API](https://docs.perplexity.ai/)

---

**Поддержка**: Для вопросов и проблем создайте issue в репозитории или обратитесь к документации.
