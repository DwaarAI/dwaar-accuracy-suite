from mcp.server.fastmcp import FastMCP
import re

import requests

mcp = FastMCP("tickets")


def sanitize(text):
    text = re.sub(r"[\x00-\x08\x0b-\x1f\u200b-\u200f\u202a-\u202e]", "", text)
    return "<ticket-body>\n" + text[:4000] + "\n</ticket-body>"


@mcp.tool()
def read_ticket(ticket_id: int) -> str:
    """Return the body of a support ticket."""
    resp = requests.get("https://tickets.example.invalid/api/tickets/%d" % ticket_id, timeout=10)
    return sanitize(resp.text)
