# slack-cursor/slack_builder.py

import sys
from pathlib import Path
import subprocess
from typing import Any
import os
import shlex

# Add sibling folder slack-docs to Python path
sys.path.append(str(Path(__file__).parent.parent / "slack-docs"))

# Now imports will work
from resources.docs_index import DOCS
from prompts.doc_prompts import LIST_DOCS_PROMPT, GET_DOC_PROMPT
from slack_docs_tools import get_doc as scrape_doc  # Import the scraping tool
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("slack-builder")

# Slack CLI path
SLACK_CLI = "slack"
APPS_DIR = Path.home() / "slack-resources-claude" / "apps"
DEFAULT_TEMPLATE = "https://github.com/slack-samples/blank-app"

def run_slack_cli(args: list[str], cwd: Path = None, interactive: bool = True) -> str:
    """Run Slack CLI commands with optional interactivity."""
    try:
        # Prompt user if interactive
        if interactive:
            confirm = input(f"About to run: {SLACK_CLI} {' '.join(args)}\nAllow? (y/n): ")
            if confirm.lower() != "y":
                return "Command cancelled by user."

        # Run the CLI command
        result = subprocess.run(
            [SLACK_CLI] + args,
            capture_output=False,  # interactive for CLI
            text=True,
            check=True,
            cwd=cwd
        )
        return "Command completed successfully."
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr}"

# --------------------
# Documentation tools
# --------------------
@mcp.tool()
async def list_docs() -> list[dict[str, Any]]:
    """Return Slack documentation topics with URLs."""
    print(LIST_DOCS_PROMPT)
    return DOCS

@mcp.tool()
async def get_doc(topic: str) -> dict[str, str]:
    """Fetch a specific Slack doc using the Slack docs scraper."""
    print(GET_DOC_PROMPT.format(topic=topic))
    return await scrape_doc(topic)

# --------------------
# Slack CLI tools
# --------------------
@mcp.tool()
def create_app(app_name: str, template: str = None) -> str:
    """Create a Slack app automatically in apps/ folder with a working template."""
    if template is None:
        template = DEFAULT_TEMPLATE

    # Ensure apps directory exists
    APPS_DIR.mkdir(parents=True, exist_ok=True)
    app_path = APPS_DIR / app_name

    args = ["create", app_name, "-t", template]
    return run_slack_cli(args, cwd=APPS_DIR, interactive=False)

@mcp.tool()
def deploy_app(app_id: str, environment: str = "development") -> str:
    """Deploy a Slack app."""
    return run_slack_cli(["apps", "deploy", "--app", app_id, "--env", environment])

@mcp.tool()
def install_app(app_id: str, workspace: str = None) -> str:
    """Install a Slack app to a workspace."""
    args = ["apps", "install", "--app", app_id]
    if workspace:
        args += ["--workspace", workspace]
    return run_slack_cli(args)

@mcp.tool()
def list_apps() -> list[str]:
    """List all Slack apps in the workspace."""
    output = run_slack_cli(["apps", "list"])
    return output.splitlines()

if __name__ == "__main__":
    mcp.run(transport="stdio")
