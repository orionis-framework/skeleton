"""
Provide a text echo handler for WebSocket clients.
"""

from orionis.http import WebSocket
from orionis.http.enums import WebSocketStatus


class EchoSocket:
    """
    Handle a WebSocket connection that echoes incoming text.
    """

    async def __call__(self, socket: WebSocket) -> None:
        """
        Echo text messages and close the connection on binary input.

        Parameters
        ----------
        socket : WebSocket
            Connection supplied by the WebSocket kernel.

        Returns
        -------
        None
            Stop when the peer disconnects or sends an unsupported message.
        """
        await socket.accept()
        async for message in socket:
            if message.isBytes():
                code = (
                    WebSocketStatus.UNSUPPORTED_DATA
                    if socket.supportsCloseDetails
                    else WebSocketStatus.NORMAL_CLOSURE
                )
                await socket.close(code=code)
                return
            await socket.sendText(message.text)
