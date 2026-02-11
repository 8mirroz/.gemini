# Token Optimization Strategies

## Prompt Compression (~30% savings)
- System prompts < 200 tokens
- Remove filler words and redundant context
- Use JSON over natural language for structured data
- Abbreviated keys in structured data

## Caching (~40% savings)
- Semantic caching for repeated queries
- Pre-generate responses for FAQ
- Cache Context7 documentation lookups

## Batching (~25% savings)
- Combine related queries into single requests
- Minimize system prompt overhead

## Smart Model Routing (4-Tier)

### Tier Priority
1. **FREE** (80% of requests) → Gemini Flash, Qwen3-Coder, Xiaomi-MiMo
2. **Low Cost** (<$0.50/1M) → Gemini Pro, GPT-4o-mini
3. **Premium** (critical only) → Claude Opus, GPT-5.2
4. **Local** (privacy/offline) → Ollama models

### Task-to-Model Mapping
| Task Type | Primary | Fallback 1 | Fallback 2 |
|-----------|---------|------------|------------|
| Quick edits | Gemini Flash | Qwen3-Coder | — |
| Coding | Qwen3-Coder-480b | GPT-4o-mini | Devstral-2 |
| Planning | Gemini Pro | GPT-5.2 | Claude Opus |
| Design | Gemini Flash | — | — |
| Research | Xiaomi-MiMo-v2 | Gemini Pro | — |
| Testing | Gemini Flash | Devstral-2 | — |
| Security | Claude Opus | Gemini Pro | — |

### Circuit Breaker
- 3 consecutive failures → provider marked unhealthy
- 60s recovery timeout before retry
- Automatic fallback on provider failure

### LiteLLM Integration
Use unified interface via `SmartModelRouter`:
```python
from agents.router import get_router, quick_select

# Quick selection
decision = await quick_select("coding", "simple")
# → qwen3-coder-480b (FREE)
```

## MCP Integration
- Use `gemini` MCP for API access
- Use `perplexity` for research tasks
- Use `context7` MCP for docs lookup
- Monitor usage via AI Studio dashboard
