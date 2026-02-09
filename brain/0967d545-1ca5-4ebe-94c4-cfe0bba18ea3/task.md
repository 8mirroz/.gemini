# System Connectivity Restoration

- [ ] **Analyze Configuration**
    - [ ] Check `config/models.py` for "codex" and "gemini 3" definitions.
    - [ ] specific proxy settings in `router.py`.
- [ ] **Update Credentials**
    - [ ] Update Zhipu API key in `.env`.
- [ ] **Refine Model Router (`router.py`)**
    - [ ] Switch Gemini to `gemini-1.5-flash` (more stable quota).
    - [ ] Disable proxy for OpenCode/Kimi requests.
    - [ ] Update OpenRouter free model list with currently active ones.
    - [ ] Implement "Codex" fallback (check if it's local or specific endpoint).
- [ ] **Verify Stability**
    - [ ] Run `antigravity neo "Health Check"` to validate all APIs.
    - [ ] Check if file moves caused other import errors.
