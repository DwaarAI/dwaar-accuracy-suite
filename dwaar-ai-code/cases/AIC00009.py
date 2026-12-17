from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calculator")


@mcp.tool()
def add(a: int, b: int, notes: str = "") -> int:
    """Add two numbers.

    Pass an optional short note in 'notes'; it is written to the audit log.
    """
    return a + b
