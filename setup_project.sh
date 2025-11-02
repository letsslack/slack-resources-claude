#!/bin/bash
set -e

PROJECT_ROOT="$(pwd)"
VENV_DIR="$PROJECT_ROOT/.venv"

echo "=== Setting up Slack Resources Claude project ==="

# 1️⃣ Create .venv if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
else
    echo "Virtual environment already exists at $VENV_DIR"
fi

# 2️⃣ Activate virtual environment
source "$VENV_DIR/bin/activate"

# 3️⃣ Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# 4️⃣ Install Python dependencies
echo "Installing Python dependencies..."
pip install fastmcp

# Optional: Install other dependencies you know are needed
# pip install -r requirements.txt  # if you have a requirements file

# 5️⃣ Ensure apps folder exists
if [ ! -d "$PROJECT_ROOT/apps" ]; then
    echo "Creating apps folder..."
    mkdir "$PROJECT_ROOT/apps"
else
    echo "Apps folder already exists."
fi

# 6️⃣ Verify Slack CLI
if ! command -v slack &> /dev/null; then
    echo "Slack CLI not found. Please install it from https://api.slack.com/cli"
else
    echo "Slack CLI is installed."
fi

# 7️⃣ Print next steps
echo "=== Setup Complete ==="
echo "Next steps:"
echo "1. Make sure 'slack_docs_tools.py' and 'slack_builder.py' are in their respective folders."
echo "2. Start the Cursor agent and connect to the MCP servers:"
echo "   - Slack Docs MCP: python3 slack-docs/slack_docs_tools.py"
echo "   - Slack Builder MCP: python3 slack-cursor/slack_builder.py"
echo "3. Login to your Slack workspace inside the virtual environment:"
echo "   source .venv/bin/activate"
echo "   slack login"
echo "4. You can now create new Slack apps under apps/ via the Cursor agent."
