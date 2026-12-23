"""
Provide usage instructions for the example MCP server.
"""

from orionis.mcp import McpResponse, Resource


class GuideResource(Resource):
    """
    Expose a plain text guide to the example MCP server.
    """

    name = "guide"
    uri = "docs://example/guide"
    description = "Read the guide to this server's example capabilities."
    mime_type = "text/plain"

    async def handle(self) -> McpResponse:
        """
        Return instructions for the echo tool and greeting prompt.

        Returns
        -------
        McpResponse
            Plain text resource identified by the registered guide URI.
        """
        return McpResponse.resource(
            self.uri,
            "Call echo with a message to return it unchanged. "
            "Request the greeting prompt with a name and an optional style.",
            self.mime_type,
        )
