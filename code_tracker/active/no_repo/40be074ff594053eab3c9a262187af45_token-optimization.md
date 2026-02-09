þ# Token Optimization Strategies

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
1. **FREE** (80% of requests) â†’ Gemini Flash, Qwen3-Coder, Xiaomi-MiMo
2. **Low Cost** (<$0.50/1M) â†’ Gemini Pro, GPT-4o-mini
3. **Premium** (critical only) â†’ Claude Opus, GPT-5.2
4. **Local** (privacy/offline) â†’ Ollama models

### Task-to-Model Mapping
| Task Type | Primary | Fallback 1 | Fallback 2 |
|-----------|---------|------------|------------|
| Quick edits | Gemini Flash | Qwen3-Coder | â€” |
| Coding | Qwen3-Coder-480b | GPT-4o-mini | Devstral-2 |
| Planning | Gemini Pro | GPT-5.2 | Claude Opus |
| Design | Gemini Flash | â€” | â€” |
| Research | Xiaomi-MiMo-v2 | Gemini Pro | â€” |
| Testing | Gemini Flash | Devstral-2 | â€” |
| Security | Claude Opus | Gemini Pro | â€” |

### Circuit Breaker
- 3 consecutive failures â†’ provider marked unhealthy
- 60s recovery timeout before retry
- Automatic fallback on provider failure

### LiteLLM Integration
Use unified interface via `SmartModelRouter`:
```python
from agents.router import get_router, quick_select

# Quick selection
decision = await quick_select("coding", "simple")
# â†’ qwen3-coder-480b (FREE)
```

## MCP Integration
- Use `gemini` MCP for API access
- Use `perplexity` for research tasks
- Use `context7` MCP for docs lookup
- Monitor usage via AI Studio dashboard
ç *cascade08çí*cascade08íó *cascade08óÔ *cascade08ÔŒ *cascade08Œ*cascade08 *cascade08—*cascade08—Ÿ *cascade08Ÿ  *cascade08 ¨*cascade08¨© *cascade08©«*cascade08«­ *cascade08­±*cascade08±³ *cascade08³›*cascade08›ª *cascade08ª¶*cascade08¶· *cascade08·¾*cascade08¾Á *cascade08ÁÆ*cascade08ÆÇ *cascade08ÇË*cascade08Ëâ *cascade08âä*cascade08äå *cascade08åö*cascade08öŸ *cascade08Ÿ¡*cascade08¡¢ *cascade08¢¨*cascade08¨© *cascade08©·*cascade08·¸ *cascade08¸»*cascade08»¼ *cascade08¼½*cascade08½¾ *cascade08¾Å*cascade08ÅÆ *cascade08ÆÑ *cascade08ÑÔ*cascade08ÔÕ *cascade08ÕÜ*cascade08Üâ *cascade08âä *cascade08äé*cascade08éî *cascade08î‚*cascade08‚ƒ *cascade08ƒ”*cascade08”— *cascade08—˜*cascade08˜™ *cascade08™¡*cascade08¡¢ *cascade08¢£*cascade08£¤ *cascade08¤¥*cascade08¥¸ *cascade08¸Ê*cascade08ÊË *cascade08ËÌ*cascade08ÌÍ *cascade08ÍÎ*cascade08ÎÏ *cascade08ÏÛ*cascade08ÛÜ *cascade08Üß*cascade08ßà *cascade08àã*cascade08ãä *cascade08äø*cascade08øù *cascade08ù‚	*cascade08‚	ƒ	 *cascade08ƒ	‘	*cascade08‘	’	 *cascade08’	 	*cascade08 	£	 *cascade08£	®	*cascade08®	±	 *cascade08±	²	 *cascade08²	µ	*cascade08µ	·	 *cascade08·	º	*cascade08º	Ë	 *cascade08Ë	Ö	*cascade08Ö	×	 *cascade08×	ë	*cascade08ë	í	 *cascade08í	ñ	*cascade08ñ	ò	 *cascade08ò	ô	*cascade08ô	ö	 *cascade08ö	’
*cascade08’
”
 *cascade08”
—
*cascade08—
š
 *cascade08š
›
*cascade08›
œ
 *cascade08œ
ž
*cascade08ž
Ÿ
 *cascade08Ÿ
À
*cascade08À
Á
 *cascade08Á
Â
*cascade08Â
Ã
 *cascade08Ã
Æ
*cascade08Æ
Ç
 *cascade08Ç
Ë
*cascade08Ë
Ì
 *cascade08Ì
æ
*cascade08æ
ç
 *cascade08ç
ò
*cascade08ò
ó
 *cascade08ó
ø
*cascade08ø
ú
 *cascade08ú
ý
*cascade08ý
‚ *cascade08‚†*cascade08†‡ *cascade08‡Ž*cascade08Ž *cascade08¸*cascade08¸º *cascade08ºÊ*cascade08ÊÌ *cascade08Ìì*cascade08ìí *cascade08íð*cascade08ðñ *cascade08ñö*cascade08ö÷ *cascade08÷ú*cascade08úü *cascade08üý*cascade08ýþ *cascade08þŒ*cascade08Œ *cascade08š*cascade08š› *cascade08›£*cascade08£¤ *cascade08¤¯*cascade08¯° *cascade08°Á*cascade08ÁÂ *cascade08ÂÉ*cascade08ÉÊ *cascade08ÊÔ*cascade08Ô *cascade08Ž*cascade08Ž *cascade08 *cascade08’ *cascade08’“*cascade08“” *cascade08”•*cascade08•– *cascade08–—*cascade08—˜ *cascade08˜œ*cascade08œž *cascade08ž¡*cascade08¡¢ *cascade08¢¤*cascade08¤¥ *cascade08¥¦*cascade08¦§ *cascade08§«*cascade08«¬ *cascade08¬°*cascade08°þ *cascade0826file:///Users/user/.gemini/rules/token-optimization.md