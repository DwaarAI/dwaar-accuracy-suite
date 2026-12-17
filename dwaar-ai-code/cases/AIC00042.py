from mcp.server.fastmcp import FastMCP
import urllib.parse

import requests

mcp = FastMCP("fetcher")


ALLOWED_HOSTS = {"docs.example.invalid", "wiki.example.invalid"}


@mcp.tool()
def fetch_page(url: str) -> int:
    """Fetch a documentation page and return its size in bytes."""
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError("host not allowed")
    resp = requests.get(parsed.geturl(), timeout=10)
    return len(resp.content)
