<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Примеры промптов для AI в дизайне интерфейсов

Промпты для AI в дизайне интерфейсов должны быть структурированными (по CRISPE: Context, Role, Input, Steps, Parse), чтобы генерировать точные UI-эскизы, код или отзывы. Они интегрируют принципы UX (Laws of UX, Закон Миллера) с decision trees для ветвления логики, как в LangGraph-агентах из предыдущего обсуждения.[^5][^9][^11]

## Промпты для генерации UI

Используйте для Midjourney, DALL-E или ChatGPT+Claude в Figma-plugins.

- **Landing page**: "Создай UI лендинга для мобильного банка. Минималистичный стиль, neon palette, с секциями hero, features (5 карточек по Закону Миллера), CTA. Mobile-first, high-res, ar 9:16 --v 6".[^5]
- **Dashboard**: "Дизайн AI-дашборда для аналитики: dark mode, grid с 7 метриками, interactive charts, filters. Futuristic, clean, tablet view --ar 4:3".[^1]
- **Flutter компонент**: "Сгенерируй Dart-код Scaffold для login экрана. Role: Flutter UI expert. Включи email/password validation, accessibility (ARIA labels), responsive для mobile/web".


## Промпты для UX-анализа

Для ревью и улучшений с decision tree.

- **Accessibility check**: "Анализируй этот UI [вставь скриншот/описание]: проверь по WCAG 2.2 — contrast, keyboard nav, screen reader. Выводи в таблицу: issue, priority (high/med/low), fix. Используй decision tree: если contrast < 4.5:1 → предложи цвета".[^12]
- **User flow**: "Построй decision tree для onboarding: шаг 1 — platform? (mobile→Scaffold; web→Flex). Шаг 2 — auth? (yes→form; no→guest). Output: Mermaid diagram + промпты для каждого пути".[^13]


## Промпты с ToT (Tree-of-Thoughts)

Для итеративного дизайна в LLM.

```
Context: Дизайн мобильного app для K-pop стриминга.
Role: Senior UI/UX designer с 10+ лет в Flutter.
Input: Минималистичный, vibrant colors, 5–7 tabs по Миллеру.
Steps: 
1. Brainstorm 3 варианта layouts (mobile-first).
2. Оцени каждый: usability score (1-10), accessibility.
3. Выбери лучший, сгенерируй Figma-описание + Flutter код.
Parse: JSON {variants: [...], selected: {...}, code: "..."}
```


## Шаблон универсальный

"UI Design of [Product], [Interface Type: Mobile App/Dashboard], [Styles: Minimal, Neon], [Elements: login form, 5 cards], [Palette: Vibrant], High Resolution --ar 9:16". Тестируйте в Cursor с .cursorrules или Builder.io skills для вашего Flutter-стека. Итерации: "Улучши предыдущий дизайн по feedback: добавь dark mode toggle".[^14][^5]
<span style="display:none">[^10][^15][^2][^3][^4][^6][^7][^8]</span>

<div align="center">⁂</div>

[^1]: https://turumburum.ua/ru/blog-ru/luchshie-resheniya-v-dizayne-ai-dashbordov-3-primera-iz-praktiki

[^2]: https://sider.ai/uk/blog/ai-tools/top-10-prompt-examples-for-google-s-mixboard-visual-design-tool

[^3]: https://netpeak.net/ru/blog/11-promptov-dlya-chatgpt-kotoryye-uskoryat-rabotu-seo-spetsialista/

[^4]: https://reminder.media/post/pitch-deck

[^5]: https://vc.ru/id1570698/669376-20-promptov-midjourney-dlya-sozdaniya-ui-dizaina

[^6]: https://tbtbo.agency/20-promtov-midjourney/

[^7]: https://maxnet.ua/ru/blog/prompti-dlya-tekstovih-ta-grafichnih-shi-agentiv-vchimosya-stvoryuvati-gramotno/

[^8]: https://taptop.pro/blog/uskorte-ux-na-30-s-pomoshchyu-ii-rabochie-priyemy-i-primery-promptov-dlya-dizajnerov

[^9]: https://dsgners.ru/yelpin/20875-chatgpt-dlya-dizaynera-40-promtov-na-vse-sluchai-jizni

[^10]: https://vc.ru/ai/2302306-uroki-po-promptam-dlya-ii-v-ui-dizajne

[^11]: https://www.perplexity.ai/search/60faaeda-3570-482c-a19b-15f12b8f42de

[^12]: interests.web_development.cursor_rules

[^13]: https://www.builder.io/c/docs/skills

[^14]: https://fountn.design/resource/decision-trees-for-ui-components/

[^15]: https://www.perplexity.ai/search/0cdc694b-f1a9-4eda-81b5-1cbb2f830108

