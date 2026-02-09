# System Performance Fix Plan

## Root Cause Analysis

### 1. Massive Data Folder Still Present
| Folder | Size | Impact |
|--------|------|--------|
| `antigravity/browser_recordings` | **8.3 GB** | Primary cause of slowdowns |
| `antigravity/brain` | 118 MB | Contains conversation logs |
| `antigravity/conversations` | 89 MB | Contains chat history |

> [!CAUTION]
> The `browser_recordings` folder was NOT moved during the earlier cleanup. This folder causes Git index operations, IDE file watching, and disk I/O to freeze.

### 2. Too Many Active MCP Servers
Currently running processes that should be disabled:
- `deepseek-mcp` (running despite `disabled: true`)
- `gemini-mcp` (running despite `disabled: true`)
- `hyperbrowser-mcp` (running despite `disabled: true`)
- `chrome-devtools-mcp` (running despite `disabled: true`)
- `cloud-run-mcp` (running despite `disabled: true`)
- `GitKraken` (running despite `disabled: true`)

> [!WARNING]
> The `disabled: true` flag is not being respected by the MCP loader, causing unnecessary CPU and memory usage.

### 3. Git Tracking Issues
The `.gitignore` is correctly configured, but Git may still have old tracked files in its index from before the exclusions were added.

---

## Proposed Fixes

### Phase 1: Move Large Data [CRITICAL]
```bash
mv /Users/user/.gemini/antigravity/browser_recordings "/Volumes/Macintosh HD - Data/IDE/gemini_clutter/"
```

### Phase 2: Fix MCP Configuration
#### [MODIFY] [mcp_config.json](file:///Users/user/.gemini/antigravity/mcp_config.json)
- Ensure all `disabled: true` servers are truly disabled by adding them to a centralized disabled list
- Remove duplicate configurations
- Verify `filesystem` MCP server is pointing to the correct directory

### Phase 3: Git Index Cleanup
```bash
git rm -r --cached antigravity/browser_recordings
git gc --aggressive --prune=now
```

---

## Verification Plan
1. Confirm `du -sh /Users/user/.gemini` shows < 1 GB
2. Verify no zombie MCP processes with `ps aux | grep node`
3. Run test script to confirm design system still works
