from orionis.support.facades import Mcp
from app.mcp.servers.example import ExampleServer

Mcp.web("/mcp", ExampleServer)
# Mcp.local("example", ExampleServer)

# Start the application with `uv run orionis serve`, then open the MCP Inspector:
# https://inspector.orionis-framework.com/
# Connect it to http://127.0.0.1:8000/mcp to explore the tool, resource, and prompt.
# The default HTTP and MCP origin allowlists already include this Inspector.
