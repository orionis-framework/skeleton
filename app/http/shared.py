"""
Share application details and public account fields with Inertia pages.
"""

from typing import TYPE_CHECKING, cast
from orionis.auth.contracts.manager import IAuthManager
from orionis.foundation.contracts.application import IApplication
from orionis.http.request import Request
from orionis.inertia import always

if TYPE_CHECKING:
    from app.models.user import User


class AccountProps:
    """
    Build the shared page properties for the current visit.
    """

    def __init__(self, auth: IAuthManager, app: IApplication) -> None:
        """
        Bind the authentication manager and application to this visit.

        Parameters
        ----------
        auth : IAuthManager
            Manager for the current identity and permission checks.
        app : IApplication
            Application that supplies the configured display name.

        Returns
        -------
        None
            Keep both services available when the page properties are resolved.
        """
        self.auth = auth
        self.app = app

    async def props(self, _request: Request) -> dict[str, object]:
        """
        Project the current identity into public Inertia properties.

        Parameters
        ----------
        _request : Request
            Request supplied by the shared properties hook for this visit.

        Returns
        -------
        dict[str, object]
            Include the application name and an always-present user value.
            Guests receive a null user.
        """
        identity = cast("User | None", self.auth.user())
        user = None
        if identity is not None:
            user = {
                "name": identity.name,
                "email": identity.email,
                "verified": identity.email_verified_at is not None,
                "canAdmin": await self.auth.can("full_access"),
            }
        return {
            "appName": self.app.config("app.name"),
            "user": always(user),
        }
