"""
Build greeting requests for MCP clients.
"""

from orionis.mcp import McpResponse, Prompt, PromptArgument


class GreetingPrompt(Prompt):
    """
    Define a greeting prompt with a required name and an optional style.
    """

    name = "greeting"
    description = "Prepare a greeting request for a named person."
    arguments = (
        PromptArgument(name="name", description="Person to greet.", required=True),
        PromptArgument(name="style", description="Greeting style.", required=False),
    )

    async def handle(self, name: str, style: str = "friendly") -> McpResponse:
        """
        Build a greeting request from the supplied name and style.

        Parameters
        ----------
        name : str
            Name of the person to greet.
        style : str, optional
            Tone of the greeting. The default is ``friendly``.

        Returns
        -------
        McpResponse
            User message requesting a greeting in the chosen style.
        """
        return McpResponse.text(f"Greet {name} in a {style} way.").asUser()
