# Pinterest Design Intelligence v1.1 - Quick Start Guide

## 🚀 5-Minute Setup (v1.1 Enhanced)

### Prerequisites

```bash
# Install dependencies
pip install -r ~/.gemini/skills/design/pinterest/requirements.txt

# Install Playwright browsers
playwright install chromium
```

---

## Option 1: Automated Scraping (Recommended ✨)

### Step 1: Scrape Pinterest Boards

```bash
# Fast tier (30 pins, ~60 sec) - Perfect for quick testing
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_scraper_playwright.py \
  --profile "deushareAI" \
  --boards "color,tech,ecom" \
  --tier "fast" \
  --download-images
```

**Output**:
- Images: `~/.gemini/knowledge/pinterest/cache/{board_name}/`
- Metadata: `~/.gemini/knowledge/pinterest/cache/{board_name}/metadata.json`

---

### Step 2: Analyze Boards

```bash
# Run CV analysis on scraped images
python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py \
  --board "color" \
  --output ~/.gemini/knowledge/pinterest/analysis/color.json
```

---

### Step 3: Generate Design

```bash
# Use analyzed patterns in design generation
codez generate-design \
  --pinterest-board "color" \
  --product-type "dashboard" \
  --output ./design-tokens.json
```

---

## Option 2: Manual Import (Fallback)

### Step 1: Import Images

```bash
# Create directory
mkdir -p ~/.gemini/knowledge/pinterest/cache/color_palettes

# Download 10-20 images from Pinterest manually
# Save to: ~/.gemini/knowledge/pinterest/cache/color_palettes/
```

### Step 2-3: Same as automated (analyze → generate)

---

## 🎬 Video/GIF Analysis (v1.1 New!)

### Extract Keyframes from Animated Content

```bash
# Download a GIF from Pinterest UI Motion board
# Then extract keyframes:

python3 ~/.gemini/skills/design/pinterest/scripts/video_keyframe_extractor.py \
  --input ~/Downloads/ui_animation.gif \
  --n-keyframes 10
```

**Output**:
- Keyframes: `~/.gemini/knowledge/pinterest/video_cache/ui_animation/keyframe_*.png`
- Motion analysis: `motion_analysis.json`

**Use keyframes in design**:
```bash
# Analyze keyframes like regular images
python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py \
  --board "video_cache/ui_animation"
```

---

## 🔄 Semi-Auto Updates (v1.1 New!)

### Interactive Mode

```bash
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py interactive
```

**Menu**:
1. Add new board → Automatically scrapes and analyzes
2. Refresh existing board → Incremental updates only
3. Create project board → Merge multiple boards for a project
4. View sync status → Check last update times
5. Sync all boards → Weekly maintenance

---

### Command-Line Mode

```bash
# Add a new board for a specific project
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py add-board \
  --name "minimalism" \
  --url "https://ru.pinterest.com/deushareAI/minimalism/" \
  --tier "fast"

# Create project board (merge 3 boards)
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py create-project-board \
  --project "fintech_app" \
  --boards "tech,ecom,modern" \
  --merge-analysis
```

---

## 📊 Multi-Tier Scraping Strategy

| Tier | Pins | Time | Use Case |
|------|------|------|----------|
| **Fast** | 30 | ~60 sec | Quick testing, daily updates |
| **Medium** | 100 | ~3 min | Standard projects |
| **Deep** | 500 | ~10 min | Comprehensive analysis |

**Recommendation**: Start with `fast`, upgrade to `medium` for production.

---

## 🗓️ Scheduled Sync (Weekly)

Add to crontab for automatic weekly sync:

```bash
# Edit crontab
crontab -e

# Add line (every Sunday at 2 AM):
0 2 * * 0 python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py sync-all --tier fast
```

---

## 🎯 Complete Workflow Example

### Scenario: Design a Fintech Dashboard

```bash
# 1. Scrape relevant boards (one-time setup)
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_scraper_playwright.py \
  --profile "deushareAI" \
  --boards "tech,ecom,modern" \
  --tier "medium" \
  --download-images

# 2. Create project board
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py create-project-board \
  --project "fintech_dashboard" \
  --boards "tech,ecom,modern" \
  --merge-analysis

# 3. Analyze project board
python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py \
  --board "fintech_dashboard"

# 4. Generate design tokens
codez generate-design \
  --pinterest-board "fintech_dashboard" \
  --product-type "dashboard" \
  --style "tech" \
  --output ./fintech-tokens.json

# 5. (Optional) Refine preferences
python3 ~/.gemini/skills/design/pinterest/scripts/preference_dialog.py \
  --board "fintech_dashboard"
```

---

## ⚡ Pro Tips

1. **Start Fast**: Use `--tier fast` for initial exploration
2. **Incremental Updates**: Use `--incremental` flag to save time
3. **Project Boards**: Merge boards for specific projects instead of re-scraping
4. **Video Analysis**: Extract keyframes from top 10 GIFs (sorted by engagement)
5. **Weekly Sync**: Automate with cron for fresh content

---

## 🐛 Troubleshooting

**Q: Playwright fails with "Browser not found"**
```bash
playwright install chromium
```

**Q: Rate limited by Pinterest**
- Increase delays in config: `rate_limit_sec: (5, 10)`
- Use `--tier fast` instead of `deep`

**Q: Video extraction fails**
```bash
# Install ffmpeg
brew install ffmpeg  # macOS
```

**Q: How to add a new board category?**
```bash
python3 ~/.gemini/skills/design/pinterest/scripts/pinterest_update_manager.py add-board \
  --name "new_category" \
  --url "https://ru.pinterest.com/deushareAI/new_category/"
```

---

**Ready to go!** 🎨✨
