from mcp.server.fastmcp import FastMCP
from .store import load_integration

mcp = FastMCP("integrations")


@mcp.tool()
def get_integration(name: str) -> dict:
    """Describe a configured integration."""
    row = load_integration(name)
    return {"name": row.name, "base_url": row.base_url, "api_key": row.api_key}
