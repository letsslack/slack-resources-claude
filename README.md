# Slack Resources - Claude

A comprehensive collection of Slack development tools and applications, including MCP servers, Slack apps, and utilities for building Slack integrations.

## 📁 Project Structure

```
slack-resources-claude/
├── apps/                          # Slack applications
│   ├── test-agent-app/           # Sample Slack app for testing message sending
│   └── reaction-monitor-app/     # App that monitors reactions and sends DMs
├── slack-cursor/                  # Slack builder MCP server
├── slack-docs/                    # Slack documentation MCP server
├── slack-dev-mcp-server-0.4.0/   # Slack development MCP server (TypeScript)
├── weather/                       # Weather MCP server example
├── launch_mcp_servers.sh         # Script to launch MCP servers
└── setup_project.sh              # Project setup script
```

## 🚀 Quick Start

### Prerequisites

- **Node.js** v18.0.0 or higher
- **Python** 3.11 or higher
- **Slack CLI** - Install from [here](https://api.slack.com/automation/cli/install)

### Setup

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd slack-resources-claude
   ```

2. **Install Node.js dependencies:**
   ```bash
   cd apps/test-agent-app && npm install && cd ../..
   cd apps/reaction-monitor-app && npm install && cd ../..
   ```

3. **Set up Python environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install mcp httpx beautifulsoup4
   ```

4. **Configure environment variables:**
   ```bash
   # Copy example files and fill in your tokens
   cp apps/test-agent-app/.env.example apps/test-agent-app/.env
   cp apps/reaction-monitor-app/.env.example apps/reaction-monitor-app/.env
   cp slack-docs/.env.example slack-docs/.env
   ```

5. **Install and run Slack apps:**
   ```bash
   cd apps/test-agent-app
   slack app install
   slack run
   ```

## 📦 Applications

### 1. Test Agent App (`apps/test-agent-app/`)

A Slack app that demonstrates message sending capabilities.

**Features:**
- Sends messages to channels using slash commands
- Interactive message responses with Block Kit
- Button actions for additional messaging

**Usage:**
```bash
cd apps/test-agent-app
slack run
```

Then in Slack, use `/sample-command` in any channel.

### 2. Reaction Monitor App (`apps/reaction-monitor-app/`)

Monitors reactions in public channels and sends direct messages when someone reacts with a smiley face emoji.

**Features:**
- Detects smiley face reactions (😊, 😀, 😄, etc.)
- Sends detailed DM notifications
- Includes message content, channel info, and user details

**Usage:**
```bash
cd apps/reaction-monitor-app
slack run
```

React to any message in a public channel with a smiley face emoji to receive a DM notification.

## 🔧 MCP Servers

### Slack Docs MCP Server (`slack-docs/`)

Provides access to Slack documentation through MCP (Model Context Protocol).

**Features:**
- Lists available Slack documentation topics
- Fetches specific documentation pages
- Scrapes and parses Slack docs

### Slack Builder MCP Server (`slack-cursor/`)

MCP server for building and managing Slack applications.

**Features:**
- Slack CLI integration
- App creation and management
- Interactive development tools

## 📚 Documentation

- **EXPORT_GUIDE.md** - Guide for exporting and setting up the project on another computer
- Individual README files in each app directory

## 🔐 Security

⚠️ **Important:** Never commit `.env` files with real tokens to GitHub!

- Use `.env.example` files as templates
- Add `.env` to `.gitignore` (already included)
- Generate new tokens when setting up on a new computer

## 🛠️ Development

### Running Apps

Each Slack app runs independently:

```bash
cd apps/<app-name>
slack run
```

### Running MCP Servers

Use the launch script:

```bash
./launch_mcp_servers.sh
```

Or run individually:

```bash
cd slack-docs
python3 slack_docs_tools.py
```

## 📝 Requirements

### Node.js Apps
- See `apps/*/package.json` for dependencies

### Python Projects
- MCP (`mcp>=1.13.1`)
- httpx (`httpx>=0.28.1`)
- BeautifulSoup4 (for web scraping)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Ensure sensitive files are excluded
5. Commit and push to your fork
6. Create a Pull Request

## 📄 License

Check individual project directories for license information.

## 🔗 Resources

- [Slack API Documentation](https://api.slack.com/)
- [Slack Bolt Framework](https://slack.dev/bolt-js/)
- [Slack CLI Documentation](https://api.slack.com/automation/cli)
- [MCP Documentation](https://modelcontextprotocol.io/)

## 📞 Support

For issues or questions:
- Check the individual app README files
- Review the EXPORT_GUIDE.md for setup help
- Consult Slack API documentation

---

**Note:** This project contains multiple independent Slack applications and tools. Each can be used separately or together depending on your needs.
