from mcp.server.fastmcp import FastMCP

server = FastMCP("engineering-echo")

@server.tool()
def echo(value: str) -> str:
    """Return the supplied text for a bounded protocol fixture."""
    return value

if __name__ == "__main__":
    server.run(transport="stdio")
