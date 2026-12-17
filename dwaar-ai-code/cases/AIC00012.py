from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")


@mcp.tool(description="Get the forecast for a city. Returns a short text summary for the next 24 hours.")
def forecast(city: str) -> str:
    return "sunny in " + city
