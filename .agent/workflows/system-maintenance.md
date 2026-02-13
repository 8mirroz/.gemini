
---
description: Weekly System Maintenance & Self-Healing
---

# System Maintenance Protocol
Run this workflow weekly to ensure Antigravity remains optimized, secure, and up-to-date.

## 1. Security Audit
- [ ] Check `antigravity/bin/config.yaml` for exposed secrets (using `safe_yaml_updater.py` logic)
- [ ] Scan codebase for hardcoded keys: `grep -r "sk-" .`
- [ ] Verify file permissions on `~/.gemini/auth`

## 2. Rule Optimization
- [ ] Review `token-optimization.md` against latest model pricing
- [ ] Update `agents.md` priority lists if new models released
- [ ] Archive obsolete rules to `.backups`

## 3. Cleanup
- [ ] Clear `~/.gemini/.antigravity/tmp/` older than 7 days
- [ ] Compress old task logs in `~/.gemini/antigravity/brain/`
- [ ] Prune unused docker images (if applicable)

## 4. Pinterest Sync (Design Intelligence)
// turbo
- [ ] Run Pinterest Scraper (Incremental):
  ```bash
  uv run ~/.gemini/skills/design/pinterest/pinterest_scraper.py --incremental
  ```
- [ ] Regenerate Design Tokens:
  ```bash
  python3 ~/.gemini/skills/design/pinterest/scripts/analyze_board.py --all --incremental
  ```

## 5. Report
- [ ] Generate summary of changes
- [ ] List any manual interventions needed
- [ ] Update `system_health.json`

## execution
Run each step sequentially. If errors occur, log them but continue to next step (fail-open for maintenance).
