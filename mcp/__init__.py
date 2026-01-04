"""
MCP (Model Context Protocol) Integration Module

This module provides both MCP Server and Client capabilities for the Finance Advisor Agent.

MCP Server:
-----------
Exposes the agent's financial tools, resources, and capabilities to LLM clients (like Claude).
LLMs can connect to this server to access:
- Financial analysis tools (spending tracker, what-if analyzer, financial planner)
- Transaction data resources
- Financial knowledge base
- Prompt templates for financial planning

MCP Client:
-----------
Allows the agent to connect to external MCP servers and use their tools.
This enables the agent to leverage external capabilities like:
- Web search
- Data retrieval
- Third-party APIs
- Other specialized tools

Architecture:
------------
mcp/
├── server/              # MCP Server - Expose agent capabilities
│   ├── server.py       # Main server entry point
│   ├── tools/          # Tool definitions
│   ├── resources/      # Resource definitions
│   └── config/         # Server configuration
└── client/             # MCP Client - Use external tools
    ├── client.py       # Client connection manager
    └── integrations/   # External tool integrations

Usage:
------
# Start MCP Server
python -m mcp.server.server

# Use MCP Client in agent
from mcp.client import MCPClient
client = MCPClient()
await client.connect("external-server-url")
"""

__version__ = "0.1.0"

from mcp.server import server as mcp_server
from mcp.client import client as mcp_client

__all__ = ["mcp_server", "mcp_client"]

# Made with Bob
