---
name: pinterest-design-intelligence
description: Analyze and integrate visual patterns from Pinterest boards into design generation. Supports manual data import + CV analysis.
---

# Pinterest Design Intelligence Skill

## Обзор

Этот skill позволяет анализировать визуальные паттерны из Pinterest профиля пользователя и интегрировать их в процесс генерации дизайна. Система использует Computer Vision для извлечения design tokens (цвета, типографика, layouts) и создания персонализированных дизайн-систем.

## Приоритетные доски (v1)

1. **Color** - Цветовые палитры и схемы
2. **Typography** - Шрифтовые системы
3. **Tech** - Технологичный и футуристичный стиль
4. **Modern & Contemporary** - Современный актуальный дизайн
5. **UI Elements** - Компоненты интерфейса
6. **E-COM** - Коммерческий дизайн и презентация продуктов

## Основные компоненты

### 1. Data Import (Automated v1.1 ✨)

**Автоматический scraping** с Playwright (3-tier подход):

```bash
# Fast tier: 30 pins, ~60 sec
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_scraper_playwright.py \
  --profile "deushareAI" \
  --boards "color,tech,ecom" \
  --tier "fast" \
  --download-images

# Medium tier: 100 pins, ~3 min
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_scraper_playwright.py \
  --profile "deushareAI" \
  --boards "tech" \
  --tier "medium" \
  --download-images
```

**Manual import** (альтернатива):
```bash
mkdir -p ~/.gemini/knowledge/pinterest/cache/color_palettes
# Скачайте изображения вручную
```

### 2. Analysis

Запустите анализ собранных изображений:

```bash
python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py \
  --board "color_palettes" \
  --output ~/.gemini/knowledge/pinterest/analysis/color_palettes.json
```

**Что анализируется**:
- Dominant colors (K-means clustering)
- Color schemes (monochromatic, complementary, triadic)
- HSL values + hex codes
- Contrast ratios (WCAG compliance)

### 3. Design Generation

Используйте извлеченные паттерны для генерации дизайна:

```bash
# С помощью Antigravity CLI
codez generate-design \
  --style "tech" \
  --pinterest-board "color_palettes" \
  --output ./design-tokens.json

# Или через Python API
python3 -c "
from skills.design.pinterest import PinterestDesignSystem
pds = PinterestDesignSystem()
tokens = pds.generate_tokens(board='tech', product_type='dashboard')
print(tokens)
"
```

## Video/GIF Analysis (v1.1 ✨)

Анализ анимированного контента с keyframe extraction:

```bash
# Extract keyframes from GIF/video
python3 ~/.gemini/skills/design/pinterest/scripts/video_keyframe_extractor.py \
  --input ~/Downloads/ui_motion_sample.gif \
  --n-keyframes 10

# Output: keyframes + motion_analysis.json
# Location: ~/.gemini/knowledge/pinterest/video_cache/
```

**Motion patterns detected**:
- Animation types: fade, slide, scale
- Frame differencing analysis
- Duration estimation

## Semi-Auto Updates (v1.1 ✨)

Удобный менеджер для фрагментарных обновлений:

```bash
# Interactive mode
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py interactive

# Add new board
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py add-board \
  --name "minimalism" \
  --url "https://ru.pinterest.com/deushareAI/minimalism/" \
  --tier "fast"

# Refresh existing board (incremental)
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py refresh-board \
  --name "tech_style" \
  --incremental

# Create project board (merge multiple boards)
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py create-project-board \
  --project "fintech_dashboard" \
  --boards "tech,ecom,modern" \
  --merge-analysis

# Sync all boards (weekly cron job)
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py sync-all --tier fast
```

## Preference Refinement (опционально)

Для уточнения визуальных предпочтений запустите интерактивный диалог:

```bash
python3 ~/.gemini/skills/design/pinterest/scripts/preference_dialog.py \
  --board "tech"
```

Система покажет примеры и задаст вопросы о том, какие элементы вам нравятся больше всего. Результаты сохраняются в `~/.gemini/knowledge/pinterest/user_preferences.json`.

## Структура данных

```
~/.gemini/knowledge/pinterest/
├── cache/                          # Imported images
│   ├── color_palettes/
│   ├── typography_systems/
│   ├── tech_style/
│   ├── modern_contemporary/
│   ├── ui_elements/
│   └── ecom_conversion/
├── analysis/                       # CV analysis results
│   ├── color_palettes.json
│   ├── typography_systems.json
│   └── ...
└── user_preferences.json          # Refined preferences
```

## Workflow Integration

Skill автоматически интегрируется с:

- **design-system workflow**: Использует Pinterest tokens как seed
- **ui-ux-pro-max**: Обогащает генерацию персональными паттернами
- **Neo Router**: Выбирает оптимальную модель на основе стиля

## Примеры использования

### Пример 1: Генерация Tech Dashboard

```bash
# 1. Импортируйте изображения из Pinterest board "Tech"
# 2. Анализируйте
python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py \
  --board "tech_style"

# 3. Генерируйте дизайн
codez generate-design \
  --pinterest-board "tech_style" \
  --product-type "dashboard" \
  --output ./tech-dashboard-tokens.json
```

**Результат**: Design tokens включают dark mode палитру, neon accents, glassmorphism эффекты из вашего Pinterest.

### Пример 2: Color Palette для E-commerce

```bash
# Используйте проанализированную доску Color
codez generate-design \
  --pinterest-board "color_palettes" \
  --product-type "ecommerce" \
  --style "luxury"
```

**Результат**: Палитра будет соответствовать luxury aesthetic из ваших сохраненных примеров.

## Обновление данных

Рекомендуемый интервал: **7 дней**

```bash
# Добавьте новые изображения в cache директорию
# Запустите повторный анализ
python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py \
  --board "color_palettes" \
  --incremental  # Анализирует только новые файлы
```

## Troubleshooting

**Q: Анализ не находит цвета**
A: Убедитесь, что изображения в формате JPG/PNG и разрешение > 500px

**Q: Как добавить новую доску?**
A: Создайте директорию в `~/gemini/knowledge/pinterest/cache/[board_name]` и импортируйте изображения

**Q: Можно ли использовать без Pinterest?**
A: Да! Положите любые изображения-референсы в cache директорию

## Roadmap v2

- Автоматический scraping (при доступности API)
- GIF/Video keyframe extraction
- Real-time monitoring новых пинов
- A/B testing вариантов дизайна
