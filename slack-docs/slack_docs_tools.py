# slack_docs/slack_docs.py

from typing import Any
from mcp.server.fastmcp import FastMCP
from resources.docs_index import DOCS
from prompts.doc_prompts import LIST_DOCS_PROMPT, GET_DOC_PROMPT
import httpx
from bs4 import BeautifulSoup

# Initialize MCP server
mcp = FastMCP("slack-docs")


@mcp.tool()
async def list_docs() -> list[dict[str, Any]]:
    """Return Slack documentation topics with URLs."""
    print(LIST_DOCS_PROMPT)  # optional logging
    return DOCS


@mcp.tool()
async def get_doc(topic: str) -> dict[str, str]:
    """Fetch and return details for a specific Slack doc topic by scraping its page."""
    print(GET_DOC_PROMPT.format(topic=topic))  # optional logging

    # Find the doc by name
    for doc in DOCS:
        if topic.lower() in doc["name"].lower():
            url = doc["url"]

            try:
                async with httpx.AsyncClient(follow_redirects=True, timeout=10.0) as client:
                    response = await client.get(url)
                    response.raise_for_status()
            except Exception as e:
                return {"name": doc["name"], "url": url, "content": f"Error fetching page: {e}"}

            # Parse the HTML
            soup = BeautifulSoup(response.text, "html.parser")

            # Get main readable text (paragraphs and headings)
            content_parts = []
            for element in soup.select("main p, main h1, main h2, main h3, main li"):
                text = element.get_text(" ", strip=True)
                if text:
                    content_parts.append(text)

            # Limit output length for readability
            content = "\n".join(content_parts[:20])

            return {
                "name": doc["name"],
                "url": str(response.url),  # return final resolved URL
                "content": content,
            }

    return {"name": topic, "url": "Documentation not found.", "content": ""}


if __name__ == "__main__":
    mcp.run(transport="stdio")
