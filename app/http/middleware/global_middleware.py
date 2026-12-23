"""
Define the application-wide HTTP middleware entry point.
"""

from orionis.http import BaseMiddleware, NextCallable, Request, Response


class GlobalMiddleware(BaseMiddleware):
    """
    Pass requests through the global middleware chain.
    """

    __slots__ = ()

    async def handle(
        self,
        request: Request,
        call_next: NextCallable,
    ) -> Response:
        """
        Continue the request without modifying the incoming data.

        Parameters
        ----------
        request : Request
            Incoming request being processed by the HTTP kernel.
        call_next : NextCallable
            Zero-argument callback that continues the middleware chain.

        Returns
        -------
        Response
            Return the response from the next middleware or route handler unchanged.
        """
        # Forward the request through the middleware chain.
        return await call_next()
