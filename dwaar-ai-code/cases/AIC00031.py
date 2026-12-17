from mcp.server.fastmcp import FastMCP
import ipaddress
import subprocess

mcp = FastMCP("netdiag")


@mcp.tool()
def ping_host(host: str) -> str:
    """Ping a host once and report whether it answered."""
    ipaddress.ip_address(host)
    code = subprocess.run(["ping", "-c", "1", host]).returncode
    return "up" if code == 0 else "down"
