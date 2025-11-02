#!/bin/bash
set -e

PROJECT_ROOT="$(pwd)"
VENV_DIR="$PROJECT_ROOT/.venv"

echo "=== Launching MCP Servers ==="

# 1️⃣ Activate virtual environment
if [ -d "$VENV_DIR" ]; then
    source "$VENV_DIR/bin/activate"
else
    echo "Virtual environment not found! Run setup_project.sh first."
    exit 1
fi

# 2️⃣ Start Slack Docs MCP server
SLACK_DOCS_LOG="$PROJECT_ROOT/slack-docs/slack_docs.log"
echo "Starting Slack Docs MCP server..."
nohup python3 "$PROJECT_ROOT/slack-docs/slack_docs_tools.py" > "$SLACK_DOCS_LOG" 2>&1 &
SLACK_DOCS_PID=$!
echo "Slack Docs MCP PID: $SLACK_DOCS_PID, logs: $SLACK_DOCS_LOG"

# 3️⃣ Start Slack Builder MCP server
SLACK_BUILDER_LOG="$PROJECT_ROOT/slack-cursor/slack_builder.log"
echo "Starting Slack Builder MCP server..."
nohup python3 "$PROJECT_ROOT/slack-cursor/slack_builder.py" > "$SLACK_BUILDER_LOG" 2>&1 &
SLACK_BUILDER_PID=$!
echo "Slack Builder MCP PID: $SLACK_BUILDER_PID, logs: $SLACK_BUILDER_LOG"

# 4️⃣ Wait a moment for servers to initialize
sleep 2

echo "=== MCP Servers Launched ==="
echo "Slack Docs PID: $SLACK_DOCS_PID"
echo "Slack Builder PID: $SLACK_BUILDER_PID"
echo "Check logs for details:"
echo " - Slack Docs: $SLACK_DOCS_LOG"
echo " - Slack Builder: $SLACK_BUILDER_LOG"

echo "You can now open the Cursor agent window and interact with both MCP servers."
echo "To stop the servers, run:"
echo "  kill $SLACK_DOCS_PID $SLACK_BUILDER_PID"
