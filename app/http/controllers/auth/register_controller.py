"""
Handle registration and email verification for browser accounts.
"""

from orionis.failure.runtime import capture
from orionis.http import HttpResponse, response
from orionis.http.default.controllers.register_controller import (
    RegisterController as BaseRegisterController,
)
from orionis.http.request import Request
from orionis.mail.entities.result import MailResult
from orionis.orm import Model
from app.http.schemas.auth.register import RegisterSchema
from app.services.account_origin import AccountOrigin


class RegisterController(BaseRegisterController):
    """
    Register new identities and send activation links from a trusted origin.
    """

    def __init__(self, origin: AccountOrigin) -> None:
        """
        Bind the origin resolver for verification mail.

        Parameters
        ----------
        origin : AccountOrigin
            Resolver for the trusted origin used in outgoing account links.

        Returns
        -------
        None
            Keep the resolver available when sending activation links.
        """
        self._origin = origin

    async def register(
        self,
        payload: RegisterSchema,
        request: Request,
    ) -> HttpResponse:
        """
        Submit the validated account details to Orionis registration.

        Parameters
        ----------
        payload : RegisterSchema
            Validated name, unique email address and matching passwords.
        request : Request
            Browser request passed to the Orionis registration flow.

        Returns
        -------
        HttpResponse
            Redirect to login after creation or render the registration form with an
            error.
        """
        # Validate the mail origin before committing an inactive account.
        try:
            self._origin.resolve()
        except ValueError as error:
            await capture(error, flow="http", phase="registration.origin")
            return (
                response.redirect("/sign-up")
                .withInput({"name": payload.name, "email": payload.email})
                .withErrors(
                    {
                        "registration": (
                            "The account could not be created. Please try again."
                        ),
                    },
                )
            )
        return await super().register(payload, request)

    async def verifyEmail(self, request: Request) -> HttpResponse:
        """
        Verify the email address and keep the activation URL private.

        Parameters
        ----------
        request : Request
            Verification request carrying the encrypted account identifier.

        Returns
        -------
        HttpResponse
            Render the result without allowing caches or referrer forwarding.
        """
        result = await super().verifyEmail(request)
        result.setHeader("Cache-Control", "no-store")
        result.setHeader("Referrer-Policy", "no-referrer")
        return result

    async def sendVerificationEmail(
        self,
        base_url: str,
        user: Model,
    ) -> MailResult:
        """
        Send the registered account a link on the trusted application origin.

        Parameters
        ----------
        base_url : str
            Request origin supplied by Orionis and ignored for account mail.
        user : Model
            Saved identity whose address will receive the activation link.

        Returns
        -------
        MailResult
            Return the delivery result reported by the configured mailer.
        """
        return await super().sendVerificationEmail(self._origin.resolve(), user)
