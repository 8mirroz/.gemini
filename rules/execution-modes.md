# Execution Modes

## Mode Detection (Automatic)

Agent automatically selects mode based on task complexity:

### Fast Mode (Auto-trigger conditions)
- Single file edit (< 50 lines changed)
- No public API changes
- No new dependencies
- No test modifications
- Keywords: "fix typo", "update config", "change value"

**Rules applied**:
- ✅ security-rules.md (always)
- ✅ core-principles.md (Context7 only if context available)
- ❌ superpowers (skip unless explicit)
- ❌ meta-prompt (skip self-eval)

### Balanced Mode (Default)
- Multi-file changes
- Existing feature modification
- Test updates required

**Rules applied**:
- ✅ All core rules
- ✅ Superpowers (optional, 50% threshold)
- ✅ Meta-prompt (simplified)

### Thorough Mode (Auto-trigger conditions)
- New feature development
- Architecture changes
- Public API modifications
- Security-sensitive code
- Keywords: "design", "architect", "refactor", "new system"

**Rules applied**:
- ✅ All rules (full enforcement)
- ✅ Superpowers (mandatory, 1% threshold)
- ✅ Full meta-prompt evaluation
