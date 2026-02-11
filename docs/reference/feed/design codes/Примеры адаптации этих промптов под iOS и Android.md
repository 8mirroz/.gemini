<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Примеры адаптации этих промптов под iOS и Android

Адаптация промптов для iOS и Android требует учета платформенных гайдлайнов: Human Interface Guidelines (HIG) для iOS (SF Pro шрифты, 44pt touch targets, Alerts) и Material Design 3 для Android (48dp touch, Snackbars, NavigationRail). Вставляйте эти специфики в CRISPE-шаблоны из предыдущих ответов, добавляя платформенные роли, компоненты и жесты (e.g., swipe down search только iOS).[^6]

## Адаптация универсального шаблона

**Базовый (из прошлого)**: Context: K-pop app | Role: Flutter expert | Steps: Mobile-first Scaffold...

```
iOS версия: Context: K-pop стриминг app для iOS 18+. Role: Apple HIG UI/UX expert. Input: Login с Face ID. Steps: 1. Cupertino Scaffold, safe areas (notch). 2. Touch targets 44pt min, SF Pro font. 3. Alerts вместо Snackbars. Parse: SwiftUI код.
Android версия: Context: Тот же app для Android 15+. Role: Material 3 expert. Input: Biometric login. Steps: 1. Material Scaffold, edge-to-edge. 2. 48dp touch, Roboto font. 3. Snackbar для feedback. Parse: Jetpack Compose код.
```


## Адаптированные примеры (Flutter cross-platform)

- **Login экран**:

```
iOS: Flutter Cupertino login: CupertinoPageScaffold, TextField с rounded 8pt corners, primary iOS blue (#007AFF), biometric via local_auth + Face ID prompt. Navigation: back swipe gesture. Output: Dart код.
Android: Material Scaffold login: ElevatedButton с elevation 2dp, accentMaterial (#018786), Fingerprint icon. Snackbar на error. Output: Dart код.
```

- **Bottom Nav (5 tabs)**:

```
iOS: CupertinoTabScaffold с 5 tabs, icon+label (tab bar height 50pt), blur effect (frosted glass). Landscape: collapse to sidebar if >iPad mini.
Android: NavigationBar с 5 items (height 80dp), label visibility labeled. Tablet: NavigationRail >600px, FAB для +action.
```


## Visual/Midjourney шаблоны

- **Dashboard**:

```
iOS: "iOS 18 Dashboard app, Mobile App, HIG compliant, SF Pro typography, large titles, vibrant iOS colors, bottom tab bar, 44pt buttons --ar 9:16 --no Android elements".
Android: "Android 15 Dashboard, Material You dynamic colors, Top App Bar + NavRail tablet, 48dp FAB, rounded 28dp cards --ar 9:16 --no iOS blur".
```


| Компонент | iOS (HIG) | Android (Material 3) |
| :-- | :-- | :-- |
| Touch targets | 44pt min | 48dp min [^6] |
| Navigation | Swipe back, Tab Bar | Gesture nav, Bottom Nav → Rail |
| Feedback | Alerts, SF Symbols | Snackbars, Material icons |
| Typography | SF Pro/NSTextStyles | Roboto, TextTheme |
| Corners | 8–12pt | 28dp (large), 12dp (small) |

**Flutter tip**: Используйте `Platform.isIOS` в LayoutBuilder для conditional widgets (Cupertino vs Material). Тестируйте: "Сгенерируй A/B варианты iOS vs Android login, оцени по HIG/Material compliance score". Для LangGraph: добавьте node "platform_detector" → conditional edge.[^10]
<span style="display:none">[^1][^11][^2][^3][^4][^5][^7][^8][^9]</span>

<div align="center">⁂</div>

[^1]: https://habr.com/ru/articles/921136/

[^2]: https://4pda.to/2025/09/30/447614/openai_opublikovala_sbornik_ii_promptov_dlya_chajnikov/

[^3]: https://neuroscribe.ru/blog/1223/150-gotovyh-promtov-dlya-nejrofotosessij-2025-besplatno-onla

[^4]: https://www.reddit.com/r/PromptEngineering/comments/1mvpfa9/prompt_strategies_i_used_to_build_and_launch_an/

[^5]: https://vc.ru/id1570698/669376-20-promptov-midjourney-dlya-sozdaniya-ui-dizaina

[^6]: https://habr.com/ru/companies/redmadrobot/articles/491674/

[^7]: https://scand.com/ru/company/blog/prompt-engineering-management-system/

[^8]: https://mrebi.com/ru/prompts/mobile-app-development/develop-mobile-database-design/

[^9]: https://zavalishev.com/projects/sophoslab

[^10]: https://langchain-ai.github.io/langgraph/tutorials/lats/lats/

[^11]: interests.web_development.cursor_rules

