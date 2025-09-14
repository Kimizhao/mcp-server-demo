"""Example showing structured output with tools.
结构化输出
如果返回类型注释兼容，工具将默认返回结构化结果。否则，它们将返回非结构化结果。

结构化输出支持以下返回类型：

Pydantic 模型（BaseModel 子类）
类型字典
具有类型提示的数据类和其他类
dict[str, T]（其中 T 是任何 JSON 可序列化类型）
原始类型（str、int、float、bool、bytes、None）- 包装在{"result": value}
通用类型（列表、元组、联合、可选等）- 包装在{"result": value}
没有类型提示的类无法序列化为结构化输出。只有具有正确注释属性的类才会转换为 Pydantic 模型以进行模式生成和验证。

结构化结果会根据注释生成的输出模式自动进行验证。这确保该工具返回类型正确、经过验证的数据，以便客户端轻松处理。

注意：为了向后兼容，非结构化结果也会返回。提供非结构化结果是为了向后兼容先前版本的 MCP 规范，并且与当前 SDK 版本中先前版本的 FastMCP 保持怪异兼容。

注意：如果工具函数的返回类型注释导致工具被归类为结构化，而这是不希望的structured_output=False，则可以通过传递 给装饰器来抑制分类@tool。
"""

from typing import TypedDict

from pydantic import BaseModel, Field

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Structured Output Example")


# Using Pydantic models for rich structured data
class WeatherData(BaseModel):
    """Weather information structure."""

    temperature: float = Field(description="Temperature in Celsius")
    humidity: float = Field(description="Humidity percentage")
    condition: str
    wind_speed: float


@mcp.tool()
def get_weather(city: str) -> WeatherData:
    """Get weather for a city - returns structured data."""
    # Simulated weather data
    return WeatherData(
        temperature=72.5,
        humidity=45.0,
        condition="sunny",
        wind_speed=5.2,
    )


# Using TypedDict for simpler structures
class LocationInfo(TypedDict):
    latitude: float
    longitude: float
    name: str


@mcp.tool()
def get_location(address: str) -> LocationInfo:
    """Get location coordinates"""
    return LocationInfo(latitude=51.5074, longitude=-0.1278, name="London, UK")


# Using dict[str, Any] for flexible schemas
@mcp.tool()
def get_statistics(data_type: str) -> dict[str, float]:
    """Get various statistics"""
    return {"mean": 42.5, "median": 40.0, "std_dev": 5.2}


# Ordinary classes with type hints work for structured output
class UserProfile:
    name: str
    age: int
    email: str | None = None

    def __init__(self, name: str, age: int, email: str | None = None):
        self.name = name
        self.age = age
        self.email = email


@mcp.tool()
def get_user(user_id: str) -> UserProfile:
    """Get user profile - returns structured data"""
    return UserProfile(name="Alice", age=30, email="alice@example.com")


# Classes WITHOUT type hints cannot be used for structured output
class UntypedConfig:
    def __init__(self, setting1, setting2):  # type: ignore[reportMissingParameterType]
        self.setting1 = setting1
        self.setting2 = setting2


@mcp.tool()
def get_config() -> UntypedConfig:
    """This returns unstructured output - no schema generated"""
    return UntypedConfig("value1", "value2")


# Lists and other types are wrapped automatically
@mcp.tool()
def list_cities() -> list[str]:
    """Get a list of cities"""
    return ["London", "Paris", "Tokyo"]
    # Returns: {"result": ["London", "Paris", "Tokyo"]}


@mcp.tool()
def get_temperature(city: str) -> float:
    """Get temperature as a simple float"""
    return 22.5
    # Returns: {"result": 22.5}