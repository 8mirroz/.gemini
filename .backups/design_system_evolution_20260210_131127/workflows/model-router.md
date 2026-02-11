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

### Context7 (Documentation)
Use for:
- Library docs lookup
- API reference queries
- Framework patterns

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

| Model | Cost/1M tokens | Speed |
|-------|----------------|-------|
| Flash | ~$0.075 | Fast |
| Sonar Pro | ~$1.00 | Search-speed |
| Pro | ~$1.25 | Medium |
| GPT-5.2 | ~$1.75 | Reasoning |

---

## Savings Estimate

With proper routing:
- 80% of tasks → Flash/Research (cost-efficient)
- 20% of tasks → Pro/GPT-5.2 (quality focused)

**Expected savings: High**
