"""
Render Inertia pages for authorized administrators.
"""

from orionis.http import Response
from orionis.http.base import BaseController
from orionis.support.facades import Inertia


class AdministrationController(BaseController):
    """
    Present the roles and users pages after permission checks.
    """

    async def roles(self) -> Response:
        """
        Render the administrative roles page.

        Returns
        -------
        Response
            Return the Roles component for the current visit.
        """
        return await Inertia.render("Roles")

    async def users(self) -> Response:
        """
        Render the administrative users page.

        Returns
        -------
        Response
            Return the Users component for the current visit.
        """
        return await Inertia.render("Users")
