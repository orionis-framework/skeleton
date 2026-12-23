"""
Define the echo endpoint for realtime hub calls.
"""

from orionis.realtime import Hub, remote


class EchoHub(Hub):
    """
    Expose a remote echo method to realtime clients.
    """

    @remote
    async def echo(self, message: str) -> str:
        """
        Return the message supplied by the client.

        Parameters
        ----------
        message : str
            Validated text supplied by the realtime client.

        Returns
        -------
        str
            Original client message.
        """
        return message
