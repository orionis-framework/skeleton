"""
Register the example MCP server for HTTP and standard input and output.
"""

from orionis.support.facades import Mcp
from app.mcp.servers.example import ExampleServer

Mcp.web("/mcp", ExampleServer)
Mcp.local("example", ExampleServer)
