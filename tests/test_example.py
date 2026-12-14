from unittest.mock import AsyncMock
from orionis.foundation.contracts.application import IApplication
from orionis.foundation.directory import Directory
from orionis.http import WebSocket, WebSocketDisconnected
from orionis.test import TestCase
from app.realtime.hubs.echo_hub import EchoHub
from app.realtime.sockets.echo_socket import EchoSocket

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

    async def testEchoHub(self) -> None:
        """
        Verify that the hub preserves the client's message.

        Returns
        -------
        None
            Check the result of the echo method.
        """
        message = "  hello  "
        self.assertEqual(await EchoHub().echo(message), message)

    async def testEchoSocket(self) -> None:
        """
        Verify that the raw endpoint echoes text until the peer disconnects.

        Returns
        -------
        None
            Check the text frame and release of the connection.
        """
        socket = AsyncMock(spec=WebSocket)
        socket.receiveText.side_effect = ["", WebSocketDisconnected()]
        await EchoSocket()(socket)
        socket.accept.assert_awaited_once_with()
        socket.sendText.assert_awaited_once_with("")
        socket.close.assert_awaited_once_with()
