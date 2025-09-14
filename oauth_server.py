"""
Run from the repository root:
    uv run examples/snippets/servers/oauth_server.py
    
验证
想要公开访问受保护资源的工具的服务器可以使用身份验证。

mcp.server.auth实现 OAuth 2.1 资源服务器功能，其中 MCP 服务器充当资源服务器 (RS)，用于验证由独立授权服务器 (AS) 颁发的令牌。这遵循MCP 授权规范，并实现了 RFC 9728（受保护的资源元数据）以用于 AS 发现。

MCP 服务器可以通过提供以下协议的实现来使用身份验证TokenVerifier：
"""

from pydantic import AnyHttpUrl

from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.fastmcp import FastMCP


class SimpleTokenVerifier(TokenVerifier):
    """Simple token verifier for demonstration."""

    async def verify_token(self, token: str) -> AccessToken | None:
        pass  # This is where you would implement actual token validation


# Create FastMCP instance as a Resource Server
mcp = FastMCP(
    "Weather Service",
    # Token verifier for authentication
    token_verifier=SimpleTokenVerifier(),
    # Auth settings for RFC 9728 Protected Resource Metadata
    auth=AuthSettings(
        issuer_url=AnyHttpUrl("https://auth.example.com"),  # Authorization Server URL
        resource_server_url=AnyHttpUrl("http://localhost:3001"),  # This server's URL
        required_scopes=["user"],
    ),
)


@mcp.tool()
async def get_weather(city: str = "London") -> dict[str, str]:
    """Get weather data for a city"""
    return {
        "city": city,
        "temperature": "22",
        "condition": "Partly cloudy",
        "humidity": "65%",
    }


if __name__ == "__main__":
    mcp.run(transport="streamable-http")