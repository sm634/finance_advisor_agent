from fastmcp import FastMCP, Context
import asyncio
# import your tool modules
from tools.example_tool import my_tool

mcp = FastMCP("AgentMCPServer")

# Example tool registration
@mcp.tool
def my_tool_func(a: int, b: int) -> int:
    """Add two numbers (example tool)."""
    return a + b

# You can add more tools/resources/prompts as needed.

if __name__ == "__main__":
    # Run HTTP transport (for example) on port 8000
    mcp.run(transport="http", host="0.0.0.0", port=8000)
