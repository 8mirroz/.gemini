# Walkthrough: Fix MCP Configuration Errors

I have fixed the tool naming violation errors caused by illegal characters in the MCP server name.

## Changes Made

### MCP Configuration

I renamed the server key in `mcp_config.json` from `@21st-dev/magic` to `magic-21st`. This ensures that all tools provided by this server (like `21st_magic_component_builder`) are correctly prefixed as `magic-21st_...`, which follows the valid naming pattern.

Additionally, I moved the `API_KEY` from the command arguments to the `env` section for better security and practice.

### Remote Server Configuration (zread, web-search-prime)

I also fixed the configuration for remote servers that were causing the error `serverUrl or command must be specified`.

- **Problem**: The configuration used `url` instead of `serverUrl`.
- **Solution**: Changed `url` to `serverUrl` for `zread`, `web-search-prime`, and `linear-mcp-server`. 
- **Optimization**: Removed the `type` property and empty `headers` which are not standard for these remote server entries in Antigravity's config.

render_diffs(file:///Users/user/.gemini/antigravity/mcp_config.json)

## Verification Results

- **Naming Convention**: The new prefix `magic-21st_` is fully compatible with the pattern `^[a-zA-Z0-9_-]{1,64}$`.
- **Remote Servers**: The error "serverUrl or command must be specified" should now be resolved.
- **API Key**: Configuration is now more standardized.

> [!IMPORTANT]
> To apply these changes, please restart your IDE or refresh the MCP servers list.
