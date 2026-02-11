# Accessibility Standards (WCAG 2.2)

## Core Principles (POUR)
- **Perceivable**: Content presentable in multiple ways
- **Operable**: UI components operable by all
- **Understandable**: Information and UI understandable
- **Robust**: Content interpretable by assistive tech

---

## Implementation Checklist

### Visual
- [ ] Contrast: 4.5:1 (text), 3:1 (large text, UI)
- [ ] No color-only information conveyance
- [ ] Text resizable to 200% without breaking layout

### Interaction
- [ ] Keyboard navigation with visible focus indicators
- [ ] Touch targets minimum 44x44px
- [ ] Support prefers-reduced-motion

### Semantic
- [ ] Semantic HTML and ARIA attributes
- [ ] Text alternatives for images
- [ ] Captions for media

### Testing
- [ ] Automated testing (axe, lighthouse)
- [ ] Manual keyboard navigation test
- [ ] Screen reader testing (VoiceOver, NVDA)
- [ ] User testing with assistive tech users
