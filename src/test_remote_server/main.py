from fastmcp import FastMCP
import random
import json

# create a fastmcp server instance
mcp = FastMCP("Simple Calculator Server")

# Tool: Add two number
@mcp.tool
def add(a: int, b: int) -> int:
    """
    Add two numbers together.

    Args:
        a: first number
        b: second number
    
    return:
        The sum of a and b
    """
    return a + b


@mcp.tool
def random_number(min_value: int = 1, max_value: int = 100) -> int:
    """
    Generate a random number within a range

    Args:
        min_value: minimum value (default: 1)
        max_value: maximum value (default: 100)

    return:
        random integer between min_value and max_value
    """
    return random.randint(min_value, max_value)


# resources: server information
@mcp.resource("info://server")
def server_info() -> str:
    """
    Get information about this server.
    """
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add", "random_number"],
        "author": "Prashik"
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)