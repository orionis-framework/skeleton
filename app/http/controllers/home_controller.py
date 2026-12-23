"""
Serve the example API route with a typed response.
"""

from orionis.http.base import BaseController
from app.http.schemas.health_response import HealthResponse


class HomeController(BaseController):
    """
    Expose a fixed status message for the example API.
    """

    async def health(self) -> HealthResponse:
        """
        Return the example API status.

        Returns
        -------
        HealthResponse
            Provide the message and status for serialization by the HTTP kernel.
        """
        return HealthResponse(message="Orionis API is working", status="healthy")
