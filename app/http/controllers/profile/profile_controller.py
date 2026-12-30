"""
Manage the signed-in user profile and password through Inertia.
"""

from typing import cast
from orionis.auth.contracts.manager import IAuthManager
from orionis.failure.runtime import capture
from orionis.foundation.contracts.application import IApplication
from orionis.http import Response
from orionis.http.base import BaseController
from orionis.http.default.schemas.change_password import ChangePasswordSchema
from orionis.support.facades import Inertia, Lang
from app.models.user import User
from app.services.account_service import AccountService

_PROFILE = "/profile"


class ProfileController(BaseController):
    """
    Limit profile updates to the account in the current session.
    """

    async def index(self) -> Response:
        """
        Display the profile using the shared account properties.

        Returns
        -------
        Response
            Return the Profile component for the authenticated visit.
        """
        return await Inertia.render("Profile")

    async def changePassword(
        self,
        payload: ChangePasswordSchema,
        auth: IAuthManager,
        accounts: AccountService,
        app: IApplication,
    ) -> Response:
        """
        Update the password and rotate the active session on success.

        Parameters
        ----------
        payload : ChangePasswordSchema
            Validated current password, new password and confirmation.
        auth : IAuthManager
            Manager that identifies the user and renews the session.
        accounts : AccountService
            Service that checks the current password and saves the new hash.
        app : IApplication
            Application providing the persistent login cookie name.

        Returns
        -------
        Response
            Redirect to the profile with a field error or a success notice and an
            expired persistent login cookie.
        """
        user = cast("User | None", auth.user())
        try:
            changed = user is not None and await accounts.changePassword(
                user,
                payload.current_password,
                payload.password,
            )
        except Exception as error:
            await capture(error, flow="http", phase="password.update")
            message = Lang.get("The password could not be updated. Please try again.")
            return Inertia.withErrors({"password": message}).redirect(_PROFILE)
        if user is None or not changed:
            error = Lang.get("The current password is incorrect.")
            return Inertia.withErrors({"current_password": error}).redirect(_PROFILE)
        await auth.login(user)
        notice = Lang.get("Your password has been updated.")
        result = Inertia.flash("notice", notice).redirect(_PROFILE)
        return result.withoutCookie(app.config("auth.remember.cookie"))
