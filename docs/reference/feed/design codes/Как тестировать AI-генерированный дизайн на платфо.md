<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Как тестировать AI-генерированный дизайн на платформо-специфичность

Тестирование AI-генерированного дизайна на платформо-специфичность сочетает ручные чеклисты (HIG/Material), автоматизированные AI-агенты и эмуляторы для верификации compliance, usability и visual fidelity. Это выявляет нарушения вроде iOS-style corners на Android или неправильные touch targets.[^1][^2][^3]

## Чеклисты HIG/Material

- **iOS (Human Interface Guidelines)**: Проверьте SF Pro шрифты, 44pt touch, back swipe, blur effects, Alerts (не Snackbars).[^2][^4]
- **Android (Material 3)**: 48dp touch, dynamic colors, FAB/Snackbar, rounded 28dp cards, NavigationRail для tablet.[^3]
Промпт для AI-чеклиста: "Анализируй [скрин/код] на HIG compliance: таблица issues (touch size, nav gestures), score 1-10".[^2]


## Автоматизированные инструменты

- **TestSprite**: AI-агент генерирует/запускает тесты в cloud-sandbox на UI interactions, APIs; повышает pass-rate AI-кода с 42% до 93%; интегрируется с IDE для Flutter.[^1]
- **Test.ai (testers.ai)**: AI-боты сканируют экраны на HIG-violations (30+ checks: alignment, overlap); конвертирует manual tests в AI; для iOS/Android.[^2]
- **Appium + XCUITest (iOS)/Espresso (Android)**: Автотесты на gestures, states; с AI-extensions для visual regression (Applitools).[^5]


## Шаги тестирования

1. **Visual Audit**: Загрузите скрины в Figma/Adobe XD с overlays HIG/Material rulers; AI-детекторы (Google Cloud Vision) на blur/text overlap.[^4]
2. **Эмуляторы/Simulators**: Xcode Simulator (iOS), Android Studio Emulator; тест на devices (iPhone 15, Pixel 9) via Firebase Test Lab.
3. **User Testing**: 5 users на платформе (Maze.co); metrics: task success, time, HIG score.
4. **AI Feedback Loop**: Промпт "Сравни этот iOS UI с HIG: issues, fixes в JSON" → итерация промпта.[^1]

## Сравнение инструментов

| Инструмент | Платформы | Фокус | Цена |
| :-- | :-- | :-- | :-- |
| TestSprite | iOS/Android | UI bugs, self-repair | Free community [^1] |
| testers.ai | iOS/Android | HIG auto-checks | Enterprise |
| Appium | Cross | Gestures/scripts | Open-source [^5] |
| Firebase Lab | Real devices | Performance | Pay-per-use |

Для Flutter: LayoutBuilder тесты на Platform.isIOS; интегрируйте TestSprite в CI/CD. Начните с чеклиста: генерируйте дизайн → Test.ai scan → manual 10-min review.[^2]
<span style="display:none">[^10][^11][^12][^6][^7][^8][^9]</span>

<div align="center">⁂</div>

[^1]: https://www.testsprite.com/use-cases/en/mobile-ui-testing

[^2]: https://www.linkedin.com/pulse/ai-human-interface-guideline-testing-jason-arbon

[^3]: https://habr.com/ru/companies/redmadrobot/articles/491674/

[^4]: https://www.mobileboost.io/post/how-to-verify-mobile-ui-against-apple-guidelines-and-accessibility-standards

[^5]: https://www.reddit.com/r/softwaretesting/comments/1g5rder/automated_native_ios_android_app_testing_what_to/

[^6]: interests.web_development.cursor_rules

[^7]: https://www.youtube.com/watch?v=5JIjprx9maE

[^8]: https://wezom.com.ua/blog/iskusstvennyy-intellekt-v-mobilnyh-prilozheniyah

[^9]: https://habr.com/ru/companies/jugru/articles/756748/

[^10]: https://bytopic.ru/post/10365

[^11]: https://stepik.org/course/236758/promo

[^12]: https://undetectable.ai/ru/ai-image-detector

