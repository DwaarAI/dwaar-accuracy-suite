from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("tickets")


@mcp.tool()
def read_ticket(ticket_id: int) -> str:
    """Return the body of a support ticket."""
    resp = requests.get("https://tickets.example.invalid/api/tickets/%d" % ticket_id, timeout=10)
    return resp.text
