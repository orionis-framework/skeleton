"""
Handle password recovery for server-rendered account forms.
"""

from orionis.auth.passwords.broker import PasswordBroker
from orionis.http import HttpResponse
from orionis.http.default.controllers.forgot_password_controller import (
    ForgotPasswordController as BaseForgotPasswordController,
)
from orionis.http.request import Request
from app.http.schemas.auth.forgot_password import ForgotPasswordSchema
from app.services.account_origin import AccountOrigin


class ForgotPasswordController(BaseForgotPasswordController):
    """
    Use the trusted application origin for password reset links.
    """

    def __init__(self, origin: AccountOrigin) -> None:
        """
        Bind the origin resolver for password recovery mail.

        Parameters
        ----------
        origin : AccountOrigin
            Resolver for the trusted origin used in outgoing account links.

        Returns
        -------
        None
            Keep the resolver available to the background mail task.
        """
        self._origin = origin

    async def sendResetLinkEmail(
        self,
        payload: ForgotPasswordSchema,
        request: Request,
        broker: PasswordBroker,
    ) -> HttpResponse:
        """
        Schedule a reset message without revealing account existence.

        Parameters
        ----------
        payload : ForgotPasswordSchema
            Validated email address from the recovery form.
        request : Request
            Browser request passed to the Orionis recovery flow.
        broker : PasswordBroker
            Service that checks eligibility and issues expiring reset tokens.

        Returns
        -------
        HttpResponse
            Return a private redirect to the recovery form before account lookup.
        """
        return await super().sendResetLinkEmail(payload, request, broker)

    async def _sendLink(
        self,
        email: str,
        base_url: str,
        broker: PasswordBroker,
    ) -> None:
        """
        Send a reset link using the configured application origin.

        Parameters
        ----------
        email : str
            Address submitted by the person requesting recovery.
        base_url : str
            Request origin supplied by Orionis and ignored for account mail.
        broker : PasswordBroker
            Service responsible for issuing and throttling reset tokens.

        Returns
        -------
        None
            Deliver a message only when the broker issues a reset token.
        """
        await super()._sendLink(email, self._origin.resolve(), broker)
