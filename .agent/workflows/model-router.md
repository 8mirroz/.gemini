---
description: Route tasks to optimal model for cost efficiency
---

# Model Router Workflow

## Purpose
Automatically select the most cost-effective model based on task complexity.

---

## Routing Rules

### Gemini Flash (Default - Cheapest)
Use for:
- Simple edits and fixes
- Code formatting
- Quick Q&A
- Syntax corrections
- File operations
- **Code completion (Temporary DeepSeek replacement)**

### Gemini Pro & GPT-5.2 (Complex Tasks)
Use for:
- Multi-step reasoning
- Architecture decisions
- Complex debugging
- Long-context analysis (> 32k tokens)
- **GPT-5.2:** Final production logic and complex planning

### Perplexity (Research & Search)
Use for:
- Latest documentation lookup
- Competitive analysis
- **Sonar Pro:** Verifying API versions and real-time tech stack info

### DeepSeek (Fallback)
*Use for efficient coding tasks via OpenRouter.*

### Kimi k2.5 (Design & UI)
Use for:
- "ui", "design", "css", "tailwind" keywords
- Vision-to-Code tasks
- Frontend component architecture

### Codex CLI (Reasoning & Refactoring)
Use for:
- "refactor", "architect", "complex"
- **o3**: Architecture planning
- **o4-mini**: Test generation and reviews

### Kilo Code (Free Tier Augmentation)
Use for:
- Local development
- Quick logic generation (GLM-4.7)

---

## Implementation

// turbo
1. Analyze incoming task complexity
2. Check if real-time search is needed (route to Perplexity)
3. Route to appropriate model:
   - tokens < 2000 + simple: Flash
   - Research/Docs: Perplexity/Context7
   - High complexity: Pro/GPT-5.2

---

## Cost Comparison

| Model | Cost/1M tokens | Application |
|-------|----------------|-------------|
| **FREE TIER** | $0 | GLM-4.7, MiniMax, Ollama, Qwen3-Next |
| Gemini Flash 3 | ~$0.10 | Defaults, Fast Edits |
| o4-mini | ~$0.50 | Fast Reasoning, Testing |
| Kimi k2.5 | ~$1.50 | UI/UX, Vision-to-Code |
| o3 / GPT-5.3 | ~$2.00 | Deep Reasoning, Refactoring |
| Claude Opus 4.6 | ~$2.50 | Security, Audit |

---

## Savings Estimate

With proper routing:
- 80% of tasks → Flash/Research (cost-efficient)
- 20% of tasks → Pro/GPT-5.2 (quality focused)

**Expected savings: High**
