"""
Handle profile password changes for authenticated browser sessions.
"""

from orionis.auth.contracts.identity_provider import IIdentityProvider
from orionis.auth.contracts.manager import IAuthManager
from orionis.foundation.contracts.application import IApplication
from orionis.hashing.contracts.hash_manager import IHashManager
from orionis.http import RedirectResponse
from orionis.http.default.controllers.profile_controller import (
    ProfileController as BaseProfileController,
)
from app.http.schemas.profile.change_password import ChangePasswordSchema


class ProfileController(BaseProfileController):
    """
    Retire the persistent login cookie after a successful password change.
    """

    def __init__(self, application: IApplication) -> None:
        """
        Resolve the configured persistent login cookie name.

        Parameters
        ----------
        application : IApplication
            Application that provides the authentication settings.

        Returns
        -------
        None
            Store the cookie name for successful password change responses.
        """
        self._remember_cookie = str(application.config("auth.remember.cookie"))

    async def changePassword(
        self,
        payload: ChangePasswordSchema,
        auth: IAuthManager,
        identities: IIdentityProvider,
        hashing: IHashManager,
    ) -> RedirectResponse:
        """
        Verify the current password and renew the session after an update.

        Parameters
        ----------
        payload : ChangePasswordSchema
            Validated current password, new password and confirmation.
        auth : IAuthManager
            Authentication manager that owns the current session.
        identities : IIdentityProvider
            Provider that verifies the submitted current password.
        hashing : IHashManager
            Hash manager that derives the replacement password hash.

        Returns
        -------
        RedirectResponse
            Redirect to the profile with an error or a success notice and an expired
            persistent login cookie.
        """
        result = await super().changePassword(
            payload=payload,
            auth=auth,
            identities=identities,
            hashing=hashing,
        )
        if "success" in (result.getFlashData() or {}):
            result.withoutCookie(self._remember_cookie)
        return result
