import random
from fastmcp import FastMCP
import json

mcp = FastMCP(name = "Simple Calculator Server")

@mcp.tool
def random_number(min_value: int = 1, max_value: int = 100) -> int:
    """Generate a random number between min_value and max_value."""
    return random.randint(min_value, max_value)

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@mcp.resource("info://server")
def get_info() -> str:
    """Get information about the server."""
    info = {
        "name": "Simple Calculator Server",
        "description": "A simple server for basic arithmetic operations.",
        "tools": ["random_number", "add"],
        "authors": "Madhav Gupta",
    }
    return json.dumps(info, indent=2)

# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    # mcp.run()