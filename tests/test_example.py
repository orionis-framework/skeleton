from orionis.foundation.contracts.application import IApplication
from orionis.foundation.directory import Directory
from orionis.test import TestCase
from app.mcp.servers.example import ExampleServer

class TestExample(TestCase):

    async def testAsyncMethod(
        self,
        app: IApplication,
        directory: Directory,
    ) -> None:
        """
        Verify that the application's root path matches the directory's root.

        Parameters
        ----------
        app : IApplication
            The application instance to test.
        directory : Directory
            The directory service to compare.

        Returns
        -------
        None
            Check that both services identify the project root.
        """
        self.assertEqual(app.path("root"), directory.root())

    def testSyncMethod(
        self,
        app: IApplication,
        directory: Directory,
    ) -> None:
        """
        Verify that the application's root path matches the directory's root.

        Parameters
        ----------
        app : IApplication
            The application instance to test.
        directory : Directory
            The directory service to compare.

        Returns
        -------
        None
            Check that both services identify the project root.
        """
        self.assertEqual(app.path("root"), directory.root())

    async def testEchoTool(self) -> None:
        """
        Verify that the registered MCP tool preserves whitespace.

        Returns
        -------
        None
            Check the text content returned by the MCP dispatcher.
        """
        client = await self.mcp(ExampleServer)
        message = "  hello  "
        response = await client.tool("echo", {"message": message})
        response.assertOk()
        self.assertEqual(
            response.message.get("result", {}).get("content"),
            [{"type": "text", "text": message}],
        )
