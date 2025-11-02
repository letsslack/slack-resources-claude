# Export Guide: Transferring This Project to Another Computer

This guide will help you export and set up the `slack-resources-claude` project on another computer.

## 📦 What to Export

### Files to Include:
- ✅ All source code files (`*.js`, `*.py`, `*.json`, `*.yml`, `*.md`)
- ✅ Configuration files (`manifest.json`, `package.json`, `pyproject.toml`, etc.)
- ✅ Scripts (`*.sh`, `*.py`)
- ✅ Documentation (`README.md`, `EXPORT_GUIDE.md`)

### Files to Exclude (will be regenerated):
- ❌ `node_modules/` - JavaScript dependencies (reinstall with `npm install`)
- ❌ `__pycache__/` - Python cache files
- ❌ `.venv/` - Python virtual environment (recreate with `python -m venv .venv`)
- ❌ `.slack/` - Slack CLI local configuration (reconfigure with `slack app install`)
- ❌ `.env` files - Environment variables (copy from `.env.example` and fill in)
- ❌ `*.log` files - Log files
- ❌ `uv.lock` - Lock files (optional, can regenerate)

## 🚀 Method 1: Using Git (Recommended)

### On Source Computer:
```bash
cd /Users/jagdeep.grewal/slack-resources-claude

# Initialize git if not already done
git init

# Add .gitignore if not present
cat > .gitignore << 'EOF'
node_modules/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
.venv/
venv/
ENV/
env/
.slack/
*.log
.env
.DS_Store
*.swp
*.swo
*~
apps/*/node_modules/
apps/*/.slack/
apps/*/*.log
EOF

# Add all files (respecting .gitignore)
git add .
git commit -m "Initial commit - Slack Resources Project"

# Create a bundle
git bundle create slack-resources-claude.bundle HEAD

# Transfer the bundle file to the new computer (USB, cloud, etc.)
```

### On New Computer:
```bash
# Clone from bundle
git clone slack-resources-claude.bundle slack-resources-claude
cd slack-resources-claude

# Install Node.js dependencies for each app
cd apps/test-agent-app && npm install && cd ../..
cd apps/reaction-monitor-app && npm install && cd ../..

# Set up Python environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt  # If you create one, or install manually

# Set up Slack apps
cd apps/test-agent-app
slack app install
cd ../reaction-monitor-app
slack app install
```

## 📦 Method 2: Using tar/zip (Simple)

### On Source Computer:
```bash
cd /Users/jagdeep.grewal/slack-resources-claude

# Create archive excluding unnecessary files
tar -czf slack-resources-claude.tar.gz \
  --exclude='node_modules' \
  --exclude='__pycache__' \
  --exclude='.venv' \
  --exclude='.slack' \
  --exclude='*.log' \
  --exclude='.env' \
  --exclude='.DS_Store' \
  --exclude='uv.lock' \
  .

# Or use zip
zip -r slack-resources-claude.zip . \
  -x "node_modules/*" \
  -x "__pycache__/*" \
  -x ".venv/*" \
  -x ".slack/*" \
  -x "*.log" \
  -x ".env" \
  -x ".DS_Store" \
  -x "uv.lock"
```

### On New Computer:
1. **Extract the archive**
   ```bash
   tar -xzf slack-resources-claude.tar.gz
   # or
   unzip slack-resources-claude.zip
   ```

2. **Install Dependencies**
   
   For Node.js apps:
   ```bash
   cd apps/test-agent-app && npm install && cd ../..
   cd apps/reaction-monitor-app && npm install && cd ../..
   ```

   For Python projects:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   
   # Install MCP dependencies
   pip install mcp httpx beautifulsoup4
   
   # Install weather dependencies
   cd weather && uv sync && cd ..
   ```

3. **Set Up Environment Variables**
   ```bash
   # Copy example files and fill in your values
   cp slack-docs/.env.example slack-docs/.env
   cp apps/test-agent-app/.env.example apps/test-agent-app/.env
   cp apps/reaction-monitor-app/.env.example apps/reaction-monitor-app/.env
   
   # Edit each .env file with your Slack tokens
   ```

4. **Install Slack Apps**
   ```bash
   cd apps/test-agent-app
   slack app install
   slack run  # To test
   
   cd ../reaction-monitor-app
   slack app install
   slack run  # To test
   ```

## 📋 Prerequisites on New Computer

### Required Software:
- **Node.js** (v18.0.0 or higher) - https://nodejs.org/
- **Python 3.11+** - https://www.python.org/
- **Slack CLI** - https://api.slack.com/automation/cli/install
- **npm** (comes with Node.js)
- **Git** (optional but recommended)

### For Python Projects:
- **uv** (for weather project) - https://github.com/astral-sh/uv
- Or use `pip` as alternative

### Slack API Setup:
1. Create/configure Slack apps in your workspace
2. Get OAuth tokens:
   - Bot User OAuth Token (`SLACK_BOT_TOKEN`)
   - App-Level Token (`SLACK_APP_TOKEN`)
3. Update `.env` files in each app directory

## 🔧 Quick Setup Script

Create a `setup.sh` on the new computer:

```bash
#!/bin/bash
set -e

echo "🚀 Setting up Slack Resources Project..."

# Install Node.js dependencies
echo "📦 Installing Node.js dependencies..."
cd apps/test-agent-app && npm install && cd ../..
cd apps/reaction-monitor-app && npm install && cd ../..

# Set up Python environment
echo "🐍 Setting up Python environment..."
python3 -m venv .venv
source .venv/bin/activate
pip install mcp httpx beautifulsoup4

# Install Slack apps
echo "🔧 Installing Slack apps..."
cd apps/test-agent-app && slack app install && cd ../..
cd apps/reaction-monitor-app && slack app install && cd ../..

echo "✅ Setup complete! Don't forget to configure .env files with your tokens."
```

## 📝 Checklist for New Computer

- [ ] Transfer project files (using Method 1 or 2)
- [ ] Install Node.js (v18+)
- [ ] Install Python 3.11+
- [ ] Install Slack CLI
- [ ] Install Node.js dependencies: `npm install` in each app
- [ ] Set up Python virtual environment
- [ ] Install Python dependencies
- [ ] Configure `.env` files with Slack tokens
- [ ] Install Slack apps: `slack app install`
- [ ] Test each app: `slack run`

## 🔐 Security Notes

- **Never commit `.env` files** with real tokens
- Use `.env.example` files as templates
- Generate new Slack app tokens if needed
- Keep sensitive credentials secure during transfer

## 📞 Troubleshooting

### "Command not found: slack"
- Install Slack CLI: https://api.slack.com/automation/cli/install
- Verify installation: `slack --version`

### "Module not found" errors
- Run `npm install` in the app directory
- Check Node.js version: `node --version` (needs v18+)

### Python import errors
- Activate virtual environment: `source .venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt` (if exists)

### Slack app installation fails
- Make sure you're logged in: `slack login`
- Check you have workspace permissions
- Verify app manifests are valid

## 🌐 Cloud Transfer Options

- **GitHub/GitLab**: Best for code, but keep tokens out
- **Dropbox/Google Drive**: For complete project transfer
- **USB Drive**: For local transfer
- **rsync/scp**: For remote server transfer

---

**Need help?** Check the README files in each app directory for specific setup instructions.
