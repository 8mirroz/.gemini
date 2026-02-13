# UI/UX Skill Orchestrator

## Purpose
Automatically select and orchestr- **UI/UX Pro Max**: Продвинутый генератор дизайн-систем (`~/.gemini/skills/ui-ux-pro-max`). Используйте `/ui-ux-pro-max` для создания комплексных систем.
- **Magic UI / 21st.dev**: Библиотеки компонентов (через MCP).

## Scope
Web, Mobile, SaaS, Platforms, Design systems, Visual style replication.

---

## Task Classification → Skill Mapping

| Task Type | Skill |
|-----------|-------|
| NEW_DESIGN | `~/.gemini/skills/ui-ux-design_SKILL.md` |
| MOBILE_ADAPTATION | `~/.gemini/skills/ui-ux-mobile-adaptation_SKILL.md` |
| DESIGN_SYSTEM | `~/.gemini/skills/auto-layout-design-system_SKILL.md` |
| STYLE_FROM_PINTEREST | `~/.gemini/skills/design/pinterest/SKILL.md` |
| UI_UX_PRO | `~/.gemini/skills/ui-ux-pro-max/SKILL.md` |

---

## Execution Order (FIXED)
0. `pinterest/SKILL.md` (Context & Style extraction)
1. `ui-ux-pro-max` (System generation)
2. `ui-ux-design_SKILL.md` (Component refinement)
3. `ui-ux-mobile-adaptation_SKILL.md` (Responsiveness)

## Model Selection (for Design Tasks)
- **Primary**: Kimi k2.5 (Thinking Mode) via `kimi-cli`
- **Fallback**: Gemini 3 Flash via `mcp`
- **Code Generation**: Qwen3-Coder-Next via `mcp`

---

## Skills Summary

### modern-ui-ux-design
Create interfaces with focus on usability, aesthetics, accessibility.
- User flows and information architecture
- Wireframes (low → high fidelity)
- WCAG 2.2 Level AA compliance

### ui-ux-mobile-adaptation
Convert desktop designs to mobile-friendly layouts.
- Mobile-first principles
- Touch targets min 44x44px
- Platform-specific patterns (iOS/Android)

### auto-layout-design-system
Build scalable design systems with auto layout principles.
- DTCG standards for design tokens
- Component variants and states
- Multi-breakpoint testing

### shadcn-ui-component-mastery
Build UI using shadcn-ui components.
- Customize via variants, not duplication
- Respect Radix accessibility patterns
- Keep components composable and stateless

### tailwind-system-design
Create scalable Tailwind CSS systems.
- Utility composition over custom CSS
- Centralize tokens in Tailwind config
- Responsive and dark-mode support
