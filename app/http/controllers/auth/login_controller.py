"""
Connect the browser login form to Orionis session authentication.
"""

from orionis.auth.contracts.manager import IAuthManager
from orionis.foundation.contracts.application import IApplication
from orionis.http import HttpResponse, response
from orionis.http.default.controllers.login_controller import (
    LoginController as BaseLoginController,
)
from orionis.http.request import Request
from app.http.schemas.auth.login import LoginSchema


class LoginController(BaseLoginController):
    """
    Authenticate validated credentials with the session guard.
    """

    def __init__(self, application: IApplication) -> None:
        """
        Load the session destination and persistent cookie policy.

        Parameters
        ----------
        application : IApplication
            Application providing the authentication configuration.

        Returns
        -------
        None
            Store the HTTPS requirement alongside the login destination.
        """
        super().__init__(application)
        self._secure_remember = application.config("auth.remember.secure")

    async def login(
        self,
        request: Request,
        payload: LoginSchema,
        auth: IAuthManager,
    ) -> HttpResponse:
        """
        Submit the login credentials to the Orionis authentication flow.

        Parameters
        ----------
        request : Request
            Browser request carrying the original remember setting.
        payload : LoginSchema
            Validated credentials and the optional persistent login preference.
        auth : IAuthManager
            Authentication manager for the current browser session.

        Returns
        -------
        HttpResponse
            Redirect to the configured home page or back to login with a generic
            credential error.
        """
        if (
            payload.remember == "on"
            and self._secure_remember
            and request.scheme != "https"
        ):
            return (
                response.redirect(self.DEFAULT_LOGIN_PATH)
                .withInput({"email": payload.email})
                .withErrors({"email": "Staying signed in requires HTTPS."})
            )
        return await super().login(request, payload, auth)
