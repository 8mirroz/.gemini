‰	---
description: Full lifecycle development flow using CrewAI Orchestration
---

# Product Lifecycle Workflow

## Purpose
End-to-end orchestration of product development from analysis to deployment.

---

## 6-Phase Lifecycle

### 1. Phase: Analyze
- **Model**: `gpt-5.2`
- **Output**: Detailed requirements doc.

### 2. Phase: Research
- **Model**: `sonar-pro` (Perplexity)
- **Tool**: `/research-and-validate`
- **Output**: Technology stack validation.

### 3. Phase: Design
- **Model**: `gemini-2.0-flash`
- **Tool**: `/design-system`
- **Output**: Figma-like spec + Tailwind config.

### 4. Phase: Code
- **Model**: `qwen3-coder-480b` / `deepseek-v3.2`
- **Skill**: `fullstack/ui-design`, `telegram/mini-apps`
- **Output**: Full-stack codebase.

### 5. Phase: Test
- **Tool**: `mcp-playwright`
- **Skill**: `fullstack/testing`
- **Output**: Green test report.

### 6. Phase: Deploy
- **Tool**: `/deploy-and-audit`
- **Output**: Live URL on Render/Vercel.

---

## Execution
// turbo
```python
from agents.system import ProductDevelopmentFlow
flow = ProductDevelopmentFlow()
result = await flow.kickoff("Create an e-commerce Mini App for a flower shop")
```
‰	*cascade082@file:///Users/user/.gemini/.agent/workflows/product-lifecycle.md