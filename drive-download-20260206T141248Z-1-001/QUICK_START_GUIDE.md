# ⚡ QUICK START GUIDE - 30 МИНУТ ДО ПЕРВОГО ПРОДУКТА

**Дата:** 6 февраля 2026  
**Цель:** Запустить систему и создать первый продукт за 30 минут

---

## 📋 Чеклист (отмечайте по мере выполнения)

### Phase 1: Setup (10 минут)
- [ ] Создать проект и virtual environment
- [ ] Установить зависимости
- [ ] Получить API ключи
- [ ] Настроить .env файл
- [ ] Создать структуру папок

### Phase 2: Configuration (10 минут)
- [ ] Скопировать код router.py
- [ ] Скопировать код system.py
- [ ] Скопировать код adaptive_system.py
- [ ] Протестировать импорты

### Phase 3: First Product (10 минут)
- [ ] Запустить test_product.py
- [ ] Проверить результат
- [ ] Deploy на Vercel
- [ ] Открыть в браузере

---

## 🚀 Step-by-Step Commands

### 1. Создать проект (2 мин)
```bash
# Создать папку проекта
mkdir ultimate-agent-system
cd ultimate-agent-system

# Создать virtual environment
python3 -m venv venv

# Активировать (macOS/Linux)
source venv/bin/activate

# Активировать (Windows)
# venv\Scripts\activate
```

### 2. Установить dependencies (3 мин)
```bash
# Создать requirements.txt
cat > requirements.txt << 'EOF'
# === Core ===
python-dotenv==1.0.1
pydantic==2.10.5
httpx==0.28.1

# === AI & Multi-Agent ===
crewai==0.98.7
crewai-tools==0.18.4
google-generativeai==0.8.3
anthropic==0.42.0
openai==1.57.2

# === Router & Gateway ===
litellm==1.56.8

# === Design & Scraping ===
beautifulsoup4==4.12.3
lxml==5.1.0

# === Database ===
supabase==2.10.0
redis==5.2.1

# === Deployment ===
vercel==5.2.0

# === Monitoring ===
sentry-sdk==2.19.2
logfire==2.3.0

# === Automation ===
schedule==1.2.2
safety==3.2.10

# === Testing ===
pytest==8.3.4
pytest-asyncio==0.24.0
EOF

# Установить все
pip install -r requirements.txt
```

### 3. Получить API ключи (5 мин)

#### 3.1 Google Gemini (БЕСПЛАТНО)
```bash
# 1. Открыть браузер
open https://aistudio.google.com/apikey

# 2. Нажать "Get API key"
# 3. Скопировать ключ (начинается с AIza...)
# 4. Сохранить в блокнот
```

#### 3.2 OpenRouter (БЕСПЛАТНО для free models)
```bash
# 1. Открыть
open https://openrouter.ai/keys

# 2. Sign up через Google
# 3. Create Key -> Copy
# 4. Сохранить (начинается с sk-or-...)
```

#### 3.3 Supabase (БЕСПЛАТНО 500MB)
```bash
# 1. Открыть
open https://supabase.com/dashboard

# 2. New Project -> Название: "agent-system-db"
# 3. Скопировать:
#    - Project URL (https://xxx.supabase.co)
#    - anon public key (eyJh...)
# 4. Сохранить
```

#### 3.4 Vercel (БЕСПЛАТНО)
```bash
# 1. Открыть
open https://vercel.com/account/tokens

# 2. Create Token -> Название: "agent-system"
# 3. Скопировать токен (начинается с vercel_...)
# 4. Сохранить
```

### 4. Создать .env файл (2 мин)
```bash
cat > .env << 'EOF'
# === AI Models ===
GEMINI_API_KEY=YOUR_GEMINI_KEY_HERE
OPENROUTER_API_KEY=YOUR_OPENROUTER_KEY_HERE
ANTHROPIC_API_KEY=optional
OPENAI_API_KEY=optional

# === Database ===
SUPABASE_URL=YOUR_SUPABASE_URL_HERE
SUPABASE_KEY=YOUR_SUPABASE_KEY_HERE
UPSTASH_REDIS_URL=optional

# === Hosting ===
VERCEL_TOKEN=YOUR_VERCEL_TOKEN_HERE
RAILWAY_TOKEN=optional

# === Monitoring ===
SENTRY_DSN=optional
LOGFIRE_TOKEN=optional

# === Environment ===
ENVIRONMENT=development
EOF

# Открыть в редакторе и вставить свои ключи
nano .env  # или: code .env (в VSCode)
```

### 5. Создать структуру папок (1 мин)
```bash
mkdir -p {agents,config,design,automation,templates,tests,deployments,monitoring,security}

# Создать __init__.py файлы
touch agents/__init__.py
touch config/__init__.py
touch design/__init__.py
touch monitoring/__init__.py
touch security/__init__.py
```

---

## 📝 Копировать основные файлы

### 6. config/models.py (копировать из ULTIMATE_SYSTEM_CONFIG_2026.md)
```bash
# Создать файл
cat > config/models.py << 'EOF'
# Скопируйте полный MODELS_REGISTRY из главного конфига
# Секция: "## 🧠 Multi-Model AI Router"
# Подсекция: "### Model Registry (20+ моделей)"

# MODELS_REGISTRY = { ... }
EOF

# Открыть и вставить код
code config/models.py
```

### 7. agents/router.py (копировать из главного конфига)
```bash
# Создать файл
cat > agents/router.py << 'EOF'
# Скопируйте полный SmartModelRouter класс
# Секция: "### Smart Router Logic"

# class SmartModelRouter: ...
EOF

code agents/router.py
```

### 8. agents/system.py (копировать из главного конфига)
```bash
cat > agents/system.py << 'EOF'
# Скопируйте ProductDevelopmentFlow класс
# Секция: "## 🎭 Multi-Agent Architecture"

# class ProductDevelopmentFlow(Flow): ...
EOF

code agents/system.py
```

### 9. design/adaptive_system.py (копировать из главного конфига)
```bash
cat > design/adaptive_system.py << 'EOF'
# Скопируйте AdaptiveDesignSystem класс
# Секция: "## 🎨 Adaptive Design System"

# class AdaptiveDesignSystem: ...
EOF

code design/adaptive_system.py
```

---

## 🧪 Тестирование (5 минут)

### 10. Создать тестовый скрипт
```bash
cat > test_system.py << 'EOF'
"""
Тестовый скрипт для проверки системы
"""
import asyncio
import os
from dotenv import load_dotenv

# Load environment
load_dotenv()

# Test 1: Check imports
print("Test 1: Checking imports...")
try:
    from config.models import MODELS_REGISTRY
    from agents.router import SmartModelRouter
    from agents.system import ProductDevelopmentFlow
    from design.adaptive_system import AdaptiveDesignSystem
    print("✅ All imports successful")
except ImportError as e:
    print(f"❌ Import failed: {e}")
    exit(1)

# Test 2: Check API keys
print("\nTest 2: Checking API keys...")
required_keys = ["GEMINI_API_KEY", "SUPABASE_URL", "VERCEL_TOKEN"]
missing_keys = []

for key in required_keys:
    if not os.getenv(key):
        missing_keys.append(key)
        print(f"❌ Missing: {key}")
    else:
        print(f"✅ Found: {key}")

if missing_keys:
    print(f"\n⚠️  Set these in .env file: {', '.join(missing_keys)}")
    exit(1)

# Test 3: Initialize router
print("\nTest 3: Initializing router...")
try:
    router = SmartModelRouter()
    print("✅ Router initialized")
except Exception as e:
    print(f"❌ Router failed: {e}")
    exit(1)

# Test 4: Model selection
print("\nTest 4: Testing model selection...")
async def test_model_selection():
    decision = await router.select_model(
        task_type="coding",
        complexity="simple",
        max_cost=0.01
    )
    print(f"✅ Selected model: {decision.model}")
    print(f"   Provider: {decision.provider}")
    print(f"   Estimated cost: ${decision.estimated_cost:.4f}")
    return decision

try:
    decision = asyncio.run(test_model_selection())
except Exception as e:
    print(f"❌ Model selection failed: {e}")
    exit(1)

# Test 5: Design system
print("\nTest 5: Testing design system...")
try:
    design_system = AdaptiveDesignSystem()
    print("✅ Design system initialized")
except Exception as e:
    print(f"❌ Design system failed: {e}")
    exit(1)

print("\n" + "="*60)
print("🎉 ALL TESTS PASSED!")
print("="*60)
print("\nSystem is ready. Run: python test_product.py")
EOF

# Запустить тесты
python test_system.py
```

**Ожидаемый output:**
```
Test 1: Checking imports...
✅ All imports successful

Test 2: Checking API keys...
✅ Found: GEMINI_API_KEY
✅ Found: SUPABASE_URL
✅ Found: VERCEL_TOKEN

Test 3: Initializing router...
✅ Router initialized

Test 4: Testing model selection...
✅ Selected model: qwen3-coder-480b
   Provider: openrouter
   Estimated cost: $0.0000

Test 5: Testing design system...
✅ Design system initialized

============================================================
🎉 ALL TESTS PASSED!
============================================================

System is ready. Run: python test_product.py
```

---

## 🚀 Создать первый продукт (10 минут)

### 11. Простой тест (landing page)
```bash
cat > test_product.py << 'EOF'
"""
Generate first product: Landing Page
"""
import asyncio
from agents.system import ProductDevelopmentFlow

async def main():
    print("🚀 Starting product build...")
    print("="*70)
    
    # Initialize flow
    flow = ProductDevelopmentFlow()
    
    # Define product
    user_input = """
    Create a modern landing page for an AI coding assistant.
    
    Features:
    - Hero section with gradient background and CTA button
    - Features grid (3 columns): "Fast", "Smart", "Secure"
    - Pricing table (3 tiers): Free, Pro ($20/mo), Team ($100/mo)
    - Contact form with email validation
    - Dark mode toggle
    - Fully responsive (mobile-first)
    
    Tech Stack:
    - Next.js 15
    - React 19
    - Tailwind CSS
    - Framer Motion for animations
    
    Deploy to: Vercel (free tier)
    """
    
    # Run flow
    print("\n⚙️  Running ProductDevelopmentFlow...\n")
    result = await flow.kickoff(user_input)
    
    # Show results
    print("\n" + "="*70)
    print("✅ PRODUCT GENERATED!")
    print("="*70)
    print(f"\n📦 Product Type: {result.get('product_type', 'Landing Page')}")
    print(f"⏱️  Time: {result.get('build_time', 'N/A')}")
    print(f"💰 Cost: ${result.get('total_cost', 0):.4f}")
    print(f"🔢 Prompts: {result.get('prompts_used', 0)}")
    
    if result.get('deployment'):
        print(f"\n🌐 Frontend: {result['deployment'].get('frontend_url', 'N/A')}")
        print(f"📊 Status: {result['deployment'].get('status', 'N/A')}")
    
    print("\n" + "="*70)
    print("\n✨ Next steps:")
    print("1. Visit the URL above")
    print("2. Check deployment logs: vercel logs")
    print("3. Make changes: Edit request and re-run")
    print("="*70)

if __name__ == "__main__":
    asyncio.run(main())
EOF

# Запустить
python test_product.py
```

### Если возникают ошибки:

#### Ошибка: "Module not found"
```bash
# Проверить структуру
ls -la agents/
ls -la config/

# Должны быть __init__.py файлы
touch agents/__init__.py
touch config/__init__.py
```

#### Ошибка: "API key invalid"
```bash
# Проверить .env
cat .env

# Убедиться что ключи без кавычек:
# ✅ GEMINI_API_KEY=AIzaXXXXX
# ❌ GEMINI_API_KEY="AIzaXXXXX"

# Пересоздать venv если нужно
deactivate
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Ошибка: "Rate limit exceeded"
```bash
# Проверить квоты
# Gemini free tier: 15 RPM (requests per minute)
# Решение: Добавить exponential backoff в router.py

# Или переключиться на другую модель:
# В router.py измените приоритет моделей
```

---

## 📊 Проверка результата (5 минут)

### 12. Открыть сгенерированный продукт
```bash
# Если deployment успешен, откроется URL
# Например: https://ai-landing-abc123.vercel.app

# Проверить локально (если нет deployment):
cd output/landing-page-ai-assistant
npm install
npm run dev

# Откроется http://localhost:3000
```

### 13. Проверить код качества
```bash
# Посмотреть сгенерированные файлы
tree output/landing-page-ai-assistant

# Должна быть структура:
# ├── pages/
# │   └── index.tsx
# ├── components/
# │   ├── Hero.tsx
# │   ├── Features.tsx
# │   ├── Pricing.tsx
# │   └── ContactForm.tsx
# ├── styles/
# │   └── globals.css
# ├── tailwind.config.js
# ├── package.json
# └── vercel.json
```

---

## 🎯 Success Checklist

По завершению Quick Start у вас должно быть:

- [x] Virtual environment активирован
- [x] Все зависимости установлены
- [x] API ключи настроены (.env)
- [x] Структура проекта создана
- [x] Основные модули скопированы
- [x] Тесты пройдены (test_system.py)
- [x] Первый продукт сгенерирован (landing page)
- [x] Продукт задеплоен на Vercel
- [x] URL открывается в браузере

**Результат:** Рабочая система за 30 минут + первый готовый продукт!

---

## 🔄 Следующие шаги

### А. Протестировать другие шаблоны
```bash
# E-commerce
python test_product.py --template ecommerce_shop

# Telegram Mini App
python test_product.py --template telegram_mini_app

# SaaS Dashboard
python test_product.py --template saas_app
```

### Б. Настроить мониторинг
```bash
# Добавить Logfire
pip install logfire
python -c "import logfire; logfire.configure()"

# Добавить Sentry
pip install sentry-sdk
# Настроить в security/monitoring.py
```

### В. Запустить auto-updater
```bash
# В отдельном терминале
python automation/auto_updater.py
```

### Г. Изучить документацию
```bash
# Открыть основной конфиг
code ULTIMATE_SYSTEM_CONFIG_2026.md

# Изучить секции:
# - Multi-Model Router (выбор моделей)
# - Multi-Agent Architecture (orchestration)
# - Adaptive Design System (дизайн)
# - Cost Optimization (экономия)
```

---

## 🆘 Troubleshooting

### Проблема 1: Медленная генерация
**Причина:** Используются premium модели  
**Решение:**
```python
# В agents/router.py измените приоритет:
# Вместо "complexity": "complex"
# Используйте "complexity": "simple"

decision = await router.select_model("coding", complexity="simple")
```

### Проблема 2: Высокая стоимость
**Причина:** Не используются free модели  
**Решение:**
```python
# В config/models.py проверьте что free модели идут первыми
# И что pricing = 0 для них

"qwen3-coder-480b": {
    "pricing": {"input": 0, "output": 0},  # Должно быть 0
}
```

### Проблема 3: Deployment failed
**Причина:** Неправильный Vercel token  
**Решение:**
```bash
# Пересоздать токен
open https://vercel.com/account/tokens

# Обновить .env
VERCEL_TOKEN=новый_токен

# Перезапустить
python test_product.py
```

---

## 📞 Поддержка

**Проблемы с Quick Start?**

1. Проверьте requirements.txt (все ли установлено)
2. Проверьте .env (правильные ли ключи)
3. Проверьте test_system.py (все ли тесты прошли)
4. Проверьте логи (python test_product.py --verbose)

**Всё ещё не работает?**
- Проверьте документацию CrewAI: https://docs.crewai.com
- Проверьте документацию LiteLLM: https://docs.litellm.ai
- Проверьте Gemini API status: https://status.gemini.google.com

---

**🎉 Поздравляем! Система готова к работе!**

Теперь вы можете генерировать готовые продукты за 5-15 промптов.

**Следующий шаг:** Откройте ULTIMATE_SYSTEM_CONFIG_2026.md и изучите продвинутые возможности.
