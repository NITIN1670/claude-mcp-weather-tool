import asyncio
import requests
from geopy.geocoders import Nominatim

from mcp.server.lowlevel.server import Server
from mcp.types import Tool, CallToolResult, TextContent
import mcp.server.stdio
import sys

print("Weather MCP server starting...", file=sys.stderr, flush=True)

# Create MCP server
server = Server(name="weathermcp", version="0.1.0")


# ---------------------------------------------------
# TOOL DISCOVERY (Claude needs this)
# ---------------------------------------------------
@server.list_tools()
async def list_tools():
    import sys
    print("Claude requested tool list", file=sys.stderr, flush=True)
    return [
        Tool(
            name="open_weather_app",
            description="Get current weather for a city",
            inputSchema={
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City name to fetch weather for"
                    }
                },
                "required": ["location"]
            },
        )
    ]


# ---------------------------------------------------
# TOOL EXECUTION
# ---------------------------------------------------
@server.call_tool()
async def open_weather_app(tool_name, arguments):

    print("Tool called with:", arguments, file=sys.stderr, flush=True)
    log(f"Tool called with: {arguments}")
    location_name = arguments.get("location")

    if not location_name:
        return CallToolResult(
            content=[TextContent(type="text", text="Missing 'location' argument")],
            isError=True,
        )

    try:
        # Geocode location
        geolocator = Nominatim(user_agent="weathermcp")
        loc = geolocator.geocode(location_name)

        if not loc:
            return CallToolResult(
                content=[TextContent(type="text", text="Location not found")],
                isError=True,
            )

        latitude = loc.latitude
        longitude = loc.longitude
        address = loc.address

        # Call Open-Meteo API
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={latitude}&longitude={longitude}"
            f"&current=temperature_2m,wind_speed_10m"
        )

        resp = requests.get(url, timeout=10)

        if resp.status_code != 200:
            return CallToolResult(
                content=[TextContent(type="text", text=f"Weather API error: {resp.status_code}")],
                isError=True,
            )

        data = resp.json()
        weather = data.get("current", {})

        temperature = weather.get("temperature_2m")
        wind_speed = weather.get("wind_speed_10m")

        result = {
            "address": address,
            "latitude": latitude,
            "longitude": longitude,
            "temperature": temperature,
            "wind_speed": wind_speed,
        }

        response_text = (
            f"Weather for {address}\n"
            f"Temperature: {temperature}°C\n"
            f"Wind Speed: {wind_speed} km/h"
        )

        return CallToolResult(
            content=[TextContent(type="text", text=response_text)],
            structuredContent=result,
            isError=False,
        )

    except Exception as e:
        return CallToolResult(
            content=[TextContent(type="text", text=f"Error: {str(e)}")],
            isError=True,
        )

def log(message):
    with open("mcp_debug.log", "a") as f:
        f.write(message + "\n")

# ---------------------------------------------------
# SERVER STARTUP
# ---------------------------------------------------
async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())