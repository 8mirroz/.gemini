# Checkpoint: System Cleanup & Optimization

## Status Report: Why the system is lagging
1. **Large Background Operations**: The `mv` command for moving several gigabytes of data (`codex.tar.gz`, `nghtcode_dashboard`) was running as a background process, consuming significant I/O and slowing down the file system.
2. **Zombie Processes**: Long-running `npx codex` commands (running for 7+ hours) were occupying terminal resources and potentially memory.
3. **Recursive Indexing**: Git and the IDE extension were attempting to index ~8GB of `browser_recordings`, causing massive CPU spikes.

## Current Progress
- [x] Identify clutter files (`PRPLX`, `drive-download`, `codex.tar.gz`, etc.).
- [x] Create archive directory `/Volumes/Macintosh HD - Data/IDE/gemini_clutter`.
- [x] Successfully moved some folders (`PRPLX`, `monitoring`, `telemetry`).
- [x] Cleaned up `aromatas` traces from the system.
- [/] **In Progress**: Moving heavy files (`codex.tar.gz`, `antigravity-browser-profile`) to the archive. This is currently blocking terminal responsiveness.

## Post-Reboot Action Plan
1. **Verify State**: Check what files remain in `.gemini`.
2. **Resume Move**: Complete moving the remaining non-essential large files to `gemini_clutter`.
3. **Clean Git**: Ensure `.git` folder is small and only tracks essential configs.
4. **Final Audit**: Confirm global system configs (`mcp-servers.json`, `rules/`, `skills/`) are intact and functional.

**REBOOT RECOMMENDED**
