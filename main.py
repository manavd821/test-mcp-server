import json
import random
import sys
from fastmcp import FastMCP

mcp = FastMCP(name = "demo server")

@mcp.tool
def add(a,b):
    """Add two numbers"""
    print(f"doing {a} + {b}", file=sys.stderr)

    return a+b

@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll n_dice 6-sided dice and return the results"""
    print(f"doing roll_dice bro", file=sys.stderr)
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.resource("info://server")
def server_info():
    "Get info about server"
    info = {
        "name" : "Simple calculator server",
        "version" : "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools" : ["add", "random_number"],
        "author" : "Manav Desai",
    }
    return json.dumps(info, indent=2)

if __name__ == "__main__":
    mcp.run(transport="http", host = "0.0.0.0", port=8000)