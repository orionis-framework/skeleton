from orionis.mcp import McpResponse, Tool
from orionis.schemas import Schema
from orionis.schemas.fields import Field
from orionis.schemas.metadata import Description

class EchoInput(Schema):
    """
    Declare the arguments accepted by the echo tool.

    Attributes
    ----------
    message : str
        Message to return without modifying its contents.
    """

    message: Field[
        str,
        Description("Text to echo unchanged, including empty strings and whitespace."),
    ]

class EchoTool(Tool[EchoInput]):

    name = "echo"

    description = "Return the supplied message without modifying it."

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
