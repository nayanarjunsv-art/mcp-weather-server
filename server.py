from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Live weather tool - fetches real-time weather data from wttr.in API
# Returns formatted weather string with temperature and conditions
# Example: "London: +20°C Sunny"
@mcp.tool()
def get_weather(location: str) -> str:
    """Get current weather for a location using wttr.in"""
    import urllib.error
    import urllib.request

    try:
        # wttr.in format parameter: 0 for one-line output
        url = f"https://wttr.in/{urllib.parse.quote(location)}?format=3"
        with urllib.request.urlopen(url, timeout=10) as response:
            return response.read().decode("utf-8").strip()
    except urllib.error.URLError as e:
        return f"Error fetching weather for {location}: {e}"
    except Exception as e:
        return f"Unexpected error: {e}"


@mcp.resource("docs://hello")
def get_hello() -> str:
    """A simple hello document"""
    return "Hello from my MCP server!"


@mcp.prompt()
def summarize_prompt(text: str) -> str:
    """Summarize the given text"""
    return f"Please summarize the following text concisely:\n\n{text}"


if __name__ == "__main__":
    # Start the MCP server - listens for stdio communication
    mcp.run()
