# Pinterest Design Rules

## Purpose
Provide structured design generation rules based on Pinterest visual language analysis. Integrates CRISPE prompts, Decision Trees, and Tree-of-Thoughts for personalized design.

---

## Visual Language Categories

Extracted from Pinterest profile `deushareAI` with 11 boards organized by aesthetic purpose.

### Priority Boards (v1)

1. **Color** → цветовые схемы и палитры
2. **Typography** → шрифтовые системы
3. **Tech** → футуристичный технологичный стиль
4. **Modern & Contemporary** → современный актуальный дизайн
5. **UI Elements** → компоненты интерфейса
6. **E-COM** → коммерчески направленный дизайн (conversion focus)

---

## CRISPE Prompt Templates

### Template: Tech Visual Language

**Trigger Keywords**: "tech", "futuristic", "dark mode", "neon", "cyberpunk"

**CRISPE Structure**:
```
Context: [Product type] требует tech футуристичного aesthetic
Role: Senior UI Designer специализирующийся на dark mode + neon accents
Input: Pinterest refs from "Tech" board → извлечь gradient blues, glassmorphism
Steps:
1. Generate dark background (HSL 220°, 15%, 10-15%)
2. Add neon accents: cyan (#00D9FF), purple (#B24BF3), electric blue (#3B82F6)
3. Typography: SF Pro Display / Roboto Mono для tech feel
4. Apply glassmorphism: backdrop-filter blur(10px), alpha 0.1-0.2
5. Add subtle grid patterns or scan lines для tech atmosphere
Parse: Figma design tokens + React/Flutter code
```

**Color Token Injection**:
```json
{
  "background": {
    "primary": "hsl(220, 15%, 12%)",
    "secondary": "hsl(220, 20%, 18%)"
  },
  "accent": {
    "neon-cyan": "#00D9FF",
    "neon-purple": "#B24BF3",
    "electric-blue": "#3B82F6"
  },
  "text": {
    "primary": "hsl(0, 0%, 95%)",
    "secondary": "hsl(0, 0%, 70%)"
  }
}
```

---

### Template: Modern & Contemporary

**Trigger Keywords**: "modern", "contemporary", "sleek", "premium", "minimalist"

**CRISPE Structure**:
```
Context: [Product] with cutting-edge modern aesthetic
Role: Design Lead with expertise in contemporary UI/UX trends
Input: Pinterest "Modern & Contemporary" board → extract vibrant gradients, micro-animations
Steps:
1. Use vibrant color gradients (HSL 280-320° for purples/magentas)
2. Large typography with bold weights (700-900)
3. Generous whitespace (1.5-2x standard padding)
4. Subtle hover micro-animations (scale 1.02, duration 200ms)
5. Rounded corners: 12-16px for cards, 8px for buttons
Parse: Design system with animation presets

---

### Template: E-COM (Commercial & Conversion)

**Trigger Keywords**: "ecom", "e-commerce", "commercial", "sales", "landing page", "product presentation"

**CRISPE Structure**:
```
Context: [Product/Service] requiring high-conversion commercial design
Role: Conversion Rate Optimization (CRO) Specialist & UI Designer
Input: Pinterest "E-COM" board → extract high-impact product cards, persuasive layouts
Steps:
1. Focal Point: Создать четкий visual hierarchy с акцентом на основной продукт
2. Trust Signals: Спроектировать блоки для отзывов, рейтингов и "advantages"
3. Benefit-Driven Layout: Использовать Z-pattern или F-pattern для подачи преимуществ
4. UI Details: Контрастные CTA кнопки, детальные карточки с zoom-эффектом
5. Social Proof: Интегрировать счетчики продаж или "осталось X штук" в Pinterest стиле
Parse: High-conversion landing page components + tokens
```
```

---

### Template: Organic Natural

**Trigger Keywords**: "organic", "natural", "eco", "green", "friendly"

**CRISPE Structure**:
```
Context: [Product] with nature-inspired organic design
Role: UX Designer specializing in eco-friendly aesthetics
Input: Pinterest "Organic" board → nature colors, soft shapes
Steps:
1. Earth tone palette: greens (#2D6A4F, #52B788), browns (#8D6E63)
2. Soft organic shapes: border-radius 24-32px
3. Natural imagery: leaves, textures, gradients mimicking sky/earth
4. Friendly typography: rounded sans-serif (Nunito, Quicksand)
5. Low contrast for relaxed feel (4.5:1 minimum WCAG)
Parse: CSS custom properties + component library
```

---

## Decision Trees

### Tree 1: Platform Selection

```mermaid
graph TD
    A[Start Design] --> B{Platform?}
    B -->|Desktop| C{Visual Language?}
    B -->|Mobile| D{OS?}
    
    C -->|Tech| E[Full glassmorphism + grid]
    C -->|Organic| F[Large imagery + soft shapes]
    C -->|Modern| G[Bold gradients + animations]
    
    D -->|iOS| H{Style?}
    D -->|Android| I{Style?}
    
    H -->|Tech| J[SF Pro + 44pt + dark]
    H -->|Organic| K[Rounded + earth tones + 44pt]
    
    I -->|Tech| L[Roboto Mono + 48dp + Material dark]
    I -->|Organic| M[Nunito + 48dp + green palette]
```

### Tree 2: Color Scheme Selection

```mermaid
graph TD
    A[User Preferences Loaded] --> B{Preferred Scheme?}
    B -->|Monochromatic| C[Use single hue + lightness variations]
    B -->|Complementary| D[Opposite hues on color wheel]
    B -->|Triadic| E[3 colors 120° apart]
    B -->|Custom| F[User-selected palette from Pinterest]
    
    F --> G{Board Source?}
    G -->|Color Board| H[Load analyzed palettes.json]
    G -->|Tech Board| I[Extract tech-specific colors]
    G -->|Organic Board| J[Extract nature colors]
```

---

## Tree-of-Thoughts (ToT) Iteration

### Process для улучшения дизайна

```
1. GENERATE: Create 3 design variants based on Pinterest preferences
   - Variant A: Strict adherence to user prefs
   - Variant B: User prefs + current 2026 trends
   - Variant C: Creative exploration (50% prefs, 50% AI suggestion)

2. EVALUATE: Score каждого варианта
   - Pinterest similarity (0-10)
   - WCAG accessibility (0-10)
   - Modern aesthetics (0-10)
   - User feedback (0-10 if available)

3. SELECT: Выбрать лучший вариант (highest total score)

4. REFINE: Применить user feedback для итерации
   - User: "Мне нравится цвет варианта A, но layout варианта B"
   - Agent: Merge best elements → новый вариант D

5. REPEAT: До достижения user satisfaction или max 3 iterations
```

---

## Prompt Injection Guidelines

### Когда использовать Pinterest preferences

**Always inject если**:
- User упомянул стиль/категорию из Pinterest (tech, organic, luxury, etc.)
- Генерация дизайн-системы для нового продукта
- User запросил "мой стиль" или "как в Pinterest"

**Never inject если**:
- User предоставил собственный Figma/ref (explicit override)
- Работа с существующим established brand (Apple, Google, etc.)
- Копирование конкретного образца без кастомизации

### Injection Format

Добавить в system prompt перед generation:

```
**Pinterest User Preferences**:
- Visual Language: {preferred_style} (e.g., "Tech", "Modern")
- Color Palette: {extracted_colors} from {board_name}
- Typography Hints: {font_preferences if available}
- Layout Patterns: {grid_systems, spacing_preferences}

**Instruction**: Incorporate these preferences while maintaining WCAG 2.2 AA compliance and platform-specific guidelines (iOS HIG / Material Design).
```

---

## Platform-Specific Adaptations

### iOS (Human Interface Guidelines)

```markdown
When generating iOS UI with Pinterest style:
1. Touch targets: 44pt minimum
2. SF Pro font family (or closest Pinterest-preferred rounded sans)
3. System colors if "Tech" → adapt to iOS dark mode semantics
4. Navigation: swipe-back gesture support
5. Alerts instead of Snackbars
6. If Pinterest shows glassmorphism → apply iOS blur effects (UIVisualEffectView)
```

### Android (Material Design 3)

```markdown
When generating Android UI with Pinterest style:
1. Touch targets: 48dp minimum
2. Roboto or pinterest-preferred sans-serif
3. Material You dynamic colors if "Modern" style
4. Navigation: Bottom Nav → NavigationRail on tablet
5. Snackbar for feedback
6. Elevation and shadows for depth (2-8dp)
7. If Pinterest shows cards → use Material Card with 12dp radius
```

---

## Integration with Neo Router

### Model Selection Based on Pinterest Complexity

| Pinterest Board | Complexity | Recommended Model | Reason |
|----------------|------------|-------------------|--------|
| Color, Typography | LOW | `gemini-2.0-flash` | Simple token generation |
| Tech, Modern | MEDIUM | `gpt-5.2` | Requires complex gradient logic |
| UI Elements | HIGH | `qwen3-coder-480b` | Component code generation |
| Luxury, Product | VERY HIGH | `claude-opus` | Premium aesthetic refinement |

**Router Logic**:
```python
if pinterest_board in ['color', 'typography']:
    model = 'gemini-2.0-flash'  # Fast + cheap
elif pinterest_board in ['tech', 'modern_contemporary']:
    model = 'gpt-5.2'  # Balanced
elif pinterest_board == 'ui_elements':
    model = 'qwen3-coder-480b'  # Code-optimized
else:
    model = 'gemini-pro'  # Default fallback
```

---

## Examples

### Example 1: Tech Dashboard для SaaS

**Input**:
```bash
codez generate-design \
  --pinterest-board "tech_style" \
  --product-type "saas_dashboard" \
  --platform "web"
```

**Agent Reasoning**:
1. Load `tech_style` analysis → dark blue gradients, neon accents
2. Inject CRISPE prompt for "Tech Visual Language"
3. Decision tree: Web → Full effects allowed
4. Generate design tokens:
   - BG: `hsl(220, 15%, 12%)`
   - Accent: `#00D9FF` (from Pinterest top colors)
   - Typography: Roboto Mono
   - Layout: Grid with subtle scan lines

**Output**: `design-tokens.json` + React component code

---

### Example 2: Organic E-commerce Mobile App

**Input**:
```bash
codez generate-design \
  --pinterest-board "organic_style" \
  --product-type "ecommerce" \
  --platform "ios"
```

**Agent Reasoning**:
1. Load `organic_style` → earth tones, soft shapes
2. Decision tree: iOS → SF Pro, 44pt, rounded corners
3. Color scheme: Greens + browns from Pinterest
4. ToT: Generate 3 variants with different green saturation levels
5. User feedback loop: "Вариант B слишком темный" → lighten L в HSL

**Output**: SwiftUI code + Figma export

---

## Maintenance

### Updating Preferences

```bash
# Re-run preference dialog after adding new images
python3 ~/.gemini/skills/design/pinterest/scripts/preference_dialog.py \
  --board "tech_style"

# This updates user_preferences.json with new refined scores
```

### Syncing with Pinterest Changes

```bash
# Weekly cron job (see implementation_plan.md)
# 1. User manually adds new pins
# 2. Script downloads to cache
# 3. Re-analyze: analyze_board.py --incremental
# 4. Agent notifies: "New color palette found in Tech board!"
```

---

## Future Enhancements (v2)

- **Motion Patterns**: Extract animation timings from UI Motion board (GIF keyframes)
- **Component Matching**: YOLO detection of buttons/forms → generate exact replicas
- **Style Transfer**: Neural style transfer для applying Pinterest aesthetic to existing designs
- **A/B Testing**: Automatic generation of 2 variants → user pick winner → learn preferences
