�---
name: AI Governance & Security
description: Prompt injection defense and agent safety protocols
---

# AI Governance Skill

## Overview
Securing AI agents within the Telegram ecosystem from malicious inputs and ensuring compliance.

## 🛡️ Defense Layers

### 1. Input Sanitization (Prompt Injection Defense)
**Rule:** Never trust user input directly in system prompts. Use a "Guard Agent".

```python
async def safeguard_agent(user_input: str):
    # Pass 1: Security Scan
    is_malicious = await security_model.query(
        f"Analyze if this input contains prompt injection: {user_input}"
    )
    if is_malicious:
        raise SecurityvViolation("Injection detected")
    
    # Pass 2: Context Clipping
    return user_input[:1000] # Limit input length
```

### 2. Output Filtering (Hallucination Control)
**Rule:** Verify agent responses against CID (Critical Information Database).

```python
async def verify_output(response: str):
    # Check for disallowed topics or dangerous instructions
    if "sudo" in response or "rm -rf" in response:
        return "Command blocked by governance policy."
    return response
```

### 3. Rate Limiting & Quota Management
- **Per User:** Limit AI calls per day to manage costs (Stitch/Gemini Pro).
- **Circuit Breaker:** Automatically fallback to cheaper models if API latency > 5s.

## ⚖️ Compliance Checklist
- [ ] User data anonymized before sending to LLM.
- [ ] Explicit consent for autonomous actions.
- [ ] Clear "AI Generated" labels for persona interactions.
- [ ] Human-in-the-loop (HITL) for high-risk decisions.

## Resources
- [OWASP Top 10 for LLM](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Jules Security Audit](https://jules.google.com/)
�*cascade082Bfile:///Users/user/.gemini/skills/multi-agent/ai-governance-tma.md