ß---
description: Research and validate libraries/APIs using Perplexity Sonar Pro
---

# Research and Validate Workflow

## Purpose
Ensure that the code is built using the latest stable versions of libraries and APIs, avoiding outdated patterns.

---

## Steps

// turbo
1. **Identify Key Dependencies**: List libraries or APIs mentioned in the request (e.g., aiogram, tailwindcss, shopify).
2. **Search via Perplexity**:
   ```
   "What is the latest stable version of [Library] and what are the major breaking changes in 2026?"
   "Provide a working code example for [Feature] using the latest [Library] version."
   ```
3. **Compare with Knowledge Base**: Check if existing KIs or local skills are outdated compared to search results.
4. **Update Context**: Use search results to inform the coding phase.

---

## Best Practices
- Always check documentation for "2026" or "Latest" keywords.
- Verify `deprecated` warnings.
- Search for "modern alternatives" if a library hasn't been updated recently.

---

## Models Used
- **Primary**: `sonar-pro` (Perplexity)
- **Fallback**: `gemini-2.0-pro` (with search enabled)
ß*cascade082Dfile:///Users/user/.gemini/.agent/workflows/research-and-validate.md