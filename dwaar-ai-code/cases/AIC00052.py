from mcp.server.fastmcp import FastMCP
from .gh import search_code

mcp = FastMCP("code-search")


@mcp.tool()
def github_search(query: str) -> list:
    """Search code in the organisation's repositories."""
    return search_code(query)
