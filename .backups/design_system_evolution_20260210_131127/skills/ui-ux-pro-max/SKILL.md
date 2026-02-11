---
name: ui-ux-pro-max
description: Use when you need to generate a design system, find UI styles, color palettes, or typography combinations.
---

# UI/UX Pro Max Skill

This skill provides access to the UI/UX Pro Max toolkit for generating design systems and finding design resources.

## Design System Generation

To generate a complete design system for a project, use the system's python script.

**Usage:**

```bash
python3 ~/.gemini/skills/ui-ux-pro-max/src/scripts/search.py "YOUR_QUERY_HERE" --design-system -p "PROJECT_NAME"
```

**Example:**

```bash
python3 ~/.gemini/skills/ui-ux-pro-max/src/scripts/search.py "Modern SaaS dashboard for fintech" --design-system -p "FinTech App"
```

## Resource Search

You can also search for specific resources:

- **Styles:** `python3 ~/.gemini/skills/ui-ux-pro-max/src/scripts/search.py "glassmorphism" --domain style`
- **Colors:** `python3 ~/.gemini/skills/ui-ux-pro-max/src/scripts/search.py "fintech" --domain color`
- **Typography:** `python3 ~/.gemini/skills/ui-ux-pro-max/src/scripts/search.py "modern sans" --domain typography`

## Workflow

1.  Analyze the user's request.
2.  If they need a full design system, run the design system generation command.
3.  Read the output (which will be a design system artifact).
4.  Use the generated design system to guide your implementation.
