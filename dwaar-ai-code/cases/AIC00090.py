from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("fetcher")


@mcp.tool()
def fetch_page(url: str) -> int:
    """Fetch a documentation page and return its size in bytes."""
    resp = requests.get(url, timeout=10)
    return len(resp.content)
