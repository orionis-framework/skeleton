"""
Serve the public welcome page and the signed-in dashboard.
"""

from orionis.http import Response
from orionis.http.base import BaseController
from orionis.metadata import VERSION
from orionis.support.facades import Inertia


class HomeController(BaseController):
    """
    Render the Inertia entry pages for guests and account holders.
    """

    async def welcome(self) -> Response:
        """
        Render the public welcome page and clear Inertia history.

        Returns
        -------
        Response
            Return the Welcome component with the installed Orionis version.
        """
        return await Inertia.render(
            "Welcome",
            {"frameworkVersion": VERSION},
            clear_history=True,
        )

    async def home(self) -> Response:
        """
        Open the dashboard for the signed-in user.

        Returns
        -------
        Response
            Return the Home component for the authenticated visit.
        """
        return await Inertia.render("Home")
