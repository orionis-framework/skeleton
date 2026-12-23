"""
Serve the authenticated dashboard route.
"""

from orionis.http import HTMLResponse, response
from orionis.http.base import BaseController


class HomeController(BaseController):
    """
    Render the home view for users with an active session.
    """

    async def home(self) -> HTMLResponse:
        """
        Display the dashboard for the signed-in user.

        Returns
        -------
        HTMLResponse
            Return the rendered home page in the authenticated layout.
        """
        return await response.view("home.index")
