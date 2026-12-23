"""
Serve administrative views after the route permission check.
"""

from orionis.http import HTMLResponse, response
from orionis.http.base import BaseController


class AdministrationController(BaseController):
    """
    Render the roles and users pages in the authenticated layout.
    """

    async def roles(self) -> HTMLResponse:
        """
        Display the administrative roles page.

        Returns
        -------
        HTMLResponse
            Return the rendered roles template in the authenticated layout.
        """
        return await response.view("admin.roles.index")

    async def users(self) -> HTMLResponse:
        """
        Display the administrative users page.

        Returns
        -------
        HTMLResponse
            Return the rendered users template in the authenticated layout.
        """
        return await response.view("admin.users.index")
