## Configuration Fix for SSE/HTTP Servers (zread, web-search-prime)

The servers `zread` and `web-search-prime` are configured with the `url` property, but Antigravity expects `serverUrl` for remote MCP servers. This results in the error: "serverUrl or command must be specified."

### Proposed Changes

#### [MODIFY] [mcp_config.json](file:///Users/user/.gemini/antigravity/mcp_config.json)

- Change `url` to `serverUrl` for `zread`, `web-search-prime`, and `linear-mcp-server`.
- (Optional) Verify if `type` is required or if it should be omitted/changed. Based on lint errors, `type` is also "not allowed", implying Antigravity might strictly follow a schema where only certain keys are valid for remote servers. I will try changing `url` to `serverUrl` first as it's the most likely fix for the specific error message.

```diff
-    "web-search-prime": {
-      "url": "https://api.z.ai/api/mcp/web_search_prime/mcp",
-      "type": "streamableHttp",
+    "web-search-prime": {
+      "serverUrl": "https://api.z.ai/api/mcp/web_search_prime/mcp",
```

## Verification Plan

### Manual Verification
- Ask the user to verify if the `zread` and `web-search-prime` servers now connect without the "serverUrl or command" error.
