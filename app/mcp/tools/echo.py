"""
Define the input schema and handler for the MCP echo tool.
"""

from orionis.mcp import McpResponse, Tool, ToolAnnotations
from orionis.schemas import Schema
from orionis.schemas.fields import Field
from orionis.schemas.metadata import Description


class EchoInput(Schema):
    """
    Declare the arguments accepted by the echo tool.

    Attributes
    ----------
    message : str
        Text to return unchanged, including any whitespace.
    """

    message: Field[
        str,
        Description("Text to echo unchanged, including empty strings and whitespace."),
    ]


class EchoTool(Tool[EchoInput]):
    """
    Expose an MCP tool that preserves the supplied text.
    """

    name = "echo"
    description = "Return the supplied message without modifying it."
    annotations = ToolAnnotations(
        read_only=True,
        destructive=False,
        idempotent=True,
        open_world=False,
    )
    input = EchoInput

    async def handle(self, payload: EchoInput) -> McpResponse:
        """
        Return the validated message as MCP text content.

        Parameters
        ----------
        payload : EchoInput
            Validated arguments supplied by the MCP client.

        Returns
        -------
        McpResponse
            Text response containing the original message.
        """
        return McpResponse.text(payload.message)
