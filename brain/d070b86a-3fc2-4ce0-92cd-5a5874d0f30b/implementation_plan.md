# Implementation Plan: Antigravity System Optimization

## Goal

Optimize the Antigravity system based on 2026 community best practices, improving security, performance, and extensibility.

---

## User Review Required

> [!CAUTION]
> **Security Priority:** 6 hardcoded API tokens in `mcp-servers.json` need migration to `.env` file.

> [!IMPORTANT]
> **Breaking Change:** Router will gain circuit breaker + semantic cache. Existing calls remain compatible.

---

## Proposed Changes

### Phase 1: Security Token Migration

#### [MODIFY] [.env](file:///Users/user/.gemini/.env)
Add migrated tokens:
- `RENDER_API_TOKEN`
- `GITHUB_PAT`
- `SUPABASE_ACCESS_TOKEN`
- `TON_API_KEY`
- `MAGIC_21ST_API_KEY`

#### [MODIFY] [mcp-servers.json](file:///Users/user/.gemini/mcp-servers.json)
Replace hardcoded tokens with `$ENV_VAR` references.

---

### Phase 2: Router Improvements

#### [NEW] [cache.py](file:///Users/user/.gemini/antigravity/toolkit/utils/cache.py)
Semantic cache implementation:
- LRU cache with TTL (1 hour default)
- Prompt similarity hashing
- ~40% cost reduction on repeated queries

#### [MODIFY] [router.py](file:///Users/user/.gemini/antigravity/toolkit/utils/router.py)
Add:
- `RouterCircuitBreaker` class (threshold=3, recovery=60s)
- Cache integration before API calls
- Health metrics logging for `self.stats`

---

### Phase 3: Ralph Loop Enhancement

#### [MODIFY] [ralph_loop.py](file:///Users/user/.gemini/antigravity/toolkit/utils/ralph_loop.py)
Add parallel validation:
```python
async def _validate_code_parallel(self, code: str, ...):
    tasks = [gate.validate(code) for gate in self.gates]
    results = await asyncio.gather(*tasks)
```

---

### Phase 4: Hooks System (Community Pattern)

#### [NEW] [hooks.py](file:///Users/user/.gemini/antigravity/toolkit/utils/hooks.py)
AfterAgent hook pattern from Gemini CLI:
- Pre/Post execution hooks
- Custom context injection
- Security policy enforcement

---

### Phase 5: agents.md Integration

#### [NEW] [agents.md](file:///Users/user/.gemini/agents.md)
Standard behavior file (community best practice):
- Default project structure
- Code style preferences
- Agent response format

---

### Phase 6: Orchestrator Decomposition (Optional)

#### [MODIFY] [orchestrator.py](file:///Users/user/.gemini/antigravity/toolkit/agents/orchestrator.py)
Extract to separate modules (if approved):
- `planner.py` - PlannerAgent
- `researcher.py` - ResearchAgent
- `architect.py` - ArchitectAgent
- `codegen.py` - CodeGenAgent

---

## Verification Plan

### Automated Tests

**Existing tests to run:**
```bash
cd /Users/user/.gemini/antigravity && python -m pytest tests/ -v
```

Files:
- `tests/test_antiq_v1_1.py` - Full workflow integration
- `tests/test_auditor.py` - Auditor agent validation
- `tests/test_context_builder.py` - RAG context builder

**New tests to add:**
- `tests/test_router_cache.py` - Cache hit/miss scenarios
- `tests/test_hooks.py` - Hook execution order

### Manual Verification

1. **Security check:** Run `grep -r "rnd_srj\|github_pat\|sbp_a19" mcp-servers.json` — should return empty after migration
2. **Cache test:** Execute same prompt twice, verify second is faster
3. **Hook test:** Add print hook, verify output on execution

---

## Backup Protocol

Before any changes:
```bash
cp -r /Users/user/.gemini/.backups/optimization_pre_$(date +%Y%m%d) /Users/user/.gemini
```
