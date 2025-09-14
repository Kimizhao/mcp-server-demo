"""
Run from the repository root:
    uv run examples/snippets/servers/streamable_config.py

Streamable HTTP Transport
Note: Streamable HTTP transport is superseding SSE transport for production deployments.

可流式传输的 HTTP 传输
注意：在生产部署中，可流式 HTTP 传输正在取代 SSE 传输。
"""

from mcp.server.fastmcp import FastMCP

# Stateful server (maintains session state)
mcp = FastMCP("StatefulServer")

# Other configuration options:
# Stateless server (no session persistence)
# mcp = FastMCP("StatelessServer", stateless_http=True)

# Stateless server (no session persistence, no sse stream with supported client)
# mcp = FastMCP("StatelessServer", stateless_http=True, json_response=True)


# Add a simple tool to demonstrate the server
@mcp.tool()
def greet(name: str = "World") -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"


# Run server with streamable_http transport
if __name__ == "__main__":
    mcp.run(transport="streamable-http")