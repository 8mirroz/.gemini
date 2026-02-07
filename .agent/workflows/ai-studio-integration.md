---
description: AI Studio integration for token monitoring and cost optimization
---

# AI Studio Integration Workflow

## Overview
This workflow integrates Google AI Studio for efficient token usage monitoring and cost optimization with your Google AI Pro subscription.

## Prerequisites
- Google AI Pro subscription active
- Gemini MCP server configured
- Access to aistudio.google.com

---

## Token Monitoring

### Via AI Studio Dashboard
1. Open https://aistudio.google.com
2. Navigate to Usage & Billing
3. Monitor daily/weekly token consumption

### Via Gemini API
Query remaining context capacity programmatically:
```javascript
const response = await gemini.countTokens({
  contents: [{ parts: [{ text: "Your prompt here" }] }]
});
console.log(`Token count: ${response.totalTokens}`);
```

---

## Cost Optimization Mode

### Automatic Model Selection
When cost optimization is enabled:

// turbo
1. Use Gemini Flash for tasks < 1000 tokens
2. Use Gemini Pro for complex reasoning > 1000 tokens
3. Use Gemini Flash for code completion tasks (DeepSeek fallback)

### Prompt Compression
// turbo
1. Summarize long documents before analysis
2. Use JSON output format instead of natural language
3. Batch related queries into single requests

---

## DeepSeek Router Setup

### Status: Paused
DeepSeek is currently disabled due to API instability.
All code completion tasks are temporarily routed to **Gemini Flash**.

---

## Monitoring Commands

// turbo
```bash
# Check Gemini API usage
curl -H "Authorization: Bearer $GEMINI_API_KEY" \
  https://generativelanguage.googleapis.com/v1beta/models

# Verify MCP connections
/mcp status
```

---

## Best Practices

1. **Batch Requests**: Combine related queries
2. **Cache Results**: Store repeated lookups
3. **Compress Prompts**: Remove filler words
4. **Use Flash First**: Default to faster model
5. **Monitor Weekly**: Review usage in AI Studio
