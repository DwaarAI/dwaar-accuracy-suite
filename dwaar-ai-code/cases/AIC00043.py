from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("netdiag")


@mcp.tool()
def ping_host(host: str) -> str:
    """Ping a host once and report whether it answered."""
    code = os.system("ping -c 1 " + host)
    return "up" if code == 0 else "down"
