# Token Optimization Strategies

## Prompt Compression (~30% savings)
## Prompt Compression (~30% savings)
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
| Quick edits | Gemini Flash (MCP) | Qwen3-Coder-Next | GLM-4.7 (Kilo Code) |
| Coding | Qwen3-Coder-Next | GPT-5.3-Codex (Codex CLI) | DeepSeek V4 |
| Coding (FREE) | GLM-4.7 (Kilo Code) | MiniMax (Kilo Code) | Ollama local |
| Planning | GPT-5.2 | Gemini 2.5 Pro | Claude Opus 4.6 |
| Design | Kimi k2.5 (OpenCode) | Gemini 3 Flash | ui-ux-pro-max skill |
| Orchestration | Kimi k2.5 Agent | o3 (Codex CLI) | Gemini 2.5 Pro |
| Reasoning | o3 (Codex CLI) | o4-mini (Codex CLI) | Claude Opus 4.6 |
| Research | Perplexity Sonar Pro | Kimi k2.5 | Gemini Pro |
| Testing | o4-mini (Codex CLI) | Gemini Flash | DeepSeek V4 |
| Security | Claude Opus 4.6 | GPT-5.3-Codex | Gemini Pro |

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
