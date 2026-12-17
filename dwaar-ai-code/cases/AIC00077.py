from mcp.server.fastmcp import FastMCP
from .store import load_integration

mcp = FastMCP("integrations")


@mcp.tool()
def get_integration(name: str) -> dict:
    """Describe a configured integration."""
    row = load_integration(name)
    return {"name": row.name, "base_url": row.base_url, "key_hint": "****" + row.api_key[-4:]}
