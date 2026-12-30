"""
Handle sign-in and sign-out for browser sessions.
"""

from orionis.auth.contracts.manager import IAuthManager
from orionis.foundation.contracts.application import IApplication
from orionis.http import Response
from orionis.http.base import BaseController
from orionis.support.facades import Inertia, Lang
from app.http.schemas.auth.login import LoginSchema


class LoginController(BaseController):
    """
    Authenticate Inertia visitors through the session guard.
    """

    async def index(self) -> Response:
        """
        Display the sign-in form.

        Returns
        -------
        Response
            Return the Login component for guests.
        """
        return await Inertia.render("Login")

    async def login(
        self,
        payload: LoginSchema,
        auth: IAuthManager,
        app: IApplication,
    ) -> Response:
        """
        Attempt a session login with the submitted credentials.

        Parameters
        ----------
        payload : LoginSchema
            Validated credentials and the optional persistent login preference.
        auth : IAuthManager
            Authentication manager that checks credentials and starts the session.
        app : IApplication
            Application providing the post-login destination.

        Returns
        -------
        Response
            Redirect to the configured home page or back to login with a generic
            credential error.
        """
        credentials = {
            "email": payload.email,
            "password": payload.password,
        }
        if not await auth.attempt(credentials, remember=payload.remember == "on"):
            error = Lang.get("These credentials do not match our records.")
            return Inertia.withErrors({"email": error}).redirect("/login")
        return Inertia.redirect(app.config("auth.session.home") or "/home")

    async def logout(self, auth: IAuthManager) -> Response:
        """
        Invalidate the current session and persistent login cookie.

        Parameters
        ----------
        auth : IAuthManager
            Authentication manager that ends the browser session.

        Returns
        -------
        Response
            Redirect the signed-out visitor to the public welcome page.
        """
        await auth.logout()
        return Inertia.redirect("/")
