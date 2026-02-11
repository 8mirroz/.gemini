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
| NEW_DESIGN | `modern-ui-ux-design` |
| MOBILE_ADAPTATION | `ui-ux-mobile-adaptation` |
| DESIGN_SYSTEM | `auto-layout-design-system` |
| STYLE_FROM_REFERENCES | `copy-design-style-from-references` |
| PINTEREST_INSPIRED | `pinterest-design-intelligence` |

---

## Execution Order (FIXED)
0. pinterest-design-intelligence (if user preferences or board specified)
1. copy-design-style-from-references (if references exist)
2. modern-ui-ux-design
3. ui-ux-mobile-adaptation
4. auto-layout-design-system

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
