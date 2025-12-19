# Brave Search MCP Server Setup Instructions

## ✅ Installation Complete!

The Brave Search MCP server has been successfully installed and configured. To complete the setup:

### 1. Get Your Brave Search API Key

1. Visit [Brave Search API](https://brave.com/search/api/)
2. Sign up for an account (Free tier: 2,000 queries/month)
3. Generate your API key from the [developer dashboard](https://api-dashboard.search.brave.com/app/keys)

### 2. Update Configuration

Replace `REPLACE_WITH_YOUR_BRAVE_API_KEY` in your MCP settings file with your actual API key:

**File Location:** `/Users/smileyxiao/Library/Application Support/Code/User/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json`

**Current Configuration:**
```json
{
  "mcpServers": {
    "github.com/brave/brave-search-mcp-server": {
      "command": "npx",
      "args": ["-y", "@brave/brave-search-mcp-server", "--transport", "stdio"],
      "env": {
        "BRAVE_API_KEY": "REPLACE_WITH_YOUR_BRAVE_API_KEY"
      }
    }
  }
}
```

### 3. Restart VS Code

After updating the API key, restart VS Code to load the new MCP server.

## 🚀 Available Tools

Once configured, you'll have access to these powerful search tools:

- **brave_web_search**: Comprehensive web search with advanced filtering
- **brave_local_search**: Local business and place search
- **brave_image_search**: Image search with thumbnails
- **brave_video_search**: Video search with metadata
- **brave_news_search**: Current news articles search
- **brave_summarizer**: AI-powered search result summaries

## 🔧 Usage Examples

Ask me to:
- "Search for latest AI trends"
- "Find images of mountain landscapes"
- "Get recent news about technology"
- "Search for local restaurants near me"
- "Find videos about machine learning tutorials"

## 📁 Server Location

The MCP server configuration has been created in:
`/Users/smileyxiao/Documents/cmb_analysis/mcp-servers/github.com/brave/brave-search-mcp-server/`

The server runs using NPX, so no local installation is required.
