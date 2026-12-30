"""
Handle registration and verification for Inertia accounts.
"""

from orionis.background.task import BackgroundTask
from orionis.failure.runtime import capture
from orionis.http import Response
from orionis.http.base import BaseController
from orionis.http.request import Request
from orionis.support.facades import Inertia, Lang
from app.http.schemas.auth.register import RegisterSchema
from app.services.account_mail_service import AccountMailService
from app.services.account_service import AccountService

_VERIFICATION_STATE = "account.verification"


class RegisterController(BaseController):
    """
    Create inactive accounts and present the result of verification.
    """

    async def index(self) -> Response:
        """
        Display the registration form.

        Returns
        -------
        Response
            Return the Register component for guests.
        """
        return await Inertia.render("Register")

    async def register(
        self,
        payload: RegisterSchema,
        accounts: AccountService,
        mail: AccountMailService,
    ) -> Response:
        """
        Create an account before scheduling its verification email.

        Parameters
        ----------
        payload : RegisterSchema
            Validated name, unique email address and matching passwords.
        accounts : AccountService
            Service that persists the inactive account.
        mail : AccountMailService
            Service that sends the activation link after the account is saved.

        Returns
        -------
        Response
            Redirect to login with an activation notice or back to registration with
            a generic error.
        """
        try:
            user = await accounts.register(
                payload.name, payload.email, payload.password
            )
        except Exception as error:
            await capture(error, flow="http", phase="registration")
            message = Lang.get("The account could not be created. Please try again.")
            return Inertia.withErrors({"email": message}).redirect("/sign-up")

        notice = Lang.get("Account created. Check your email to activate it.")
        return (
            Inertia.flash("notice", notice)
            .redirect("/login")
            .withBackground(BackgroundTask(mail.sendVerification, user))
        )

    async def verifyEmail(
        self,
        request: Request,
        accounts: AccountService,
    ) -> Response:
        """
        Remove the verification identifier before displaying the outcome.

        Parameters
        ----------
        request : Request
            Request containing the verification query or saved session result.
        accounts : AccountService
            Service that verifies the account identifier and activates the user.

        Returns
        -------
        Response
            Redirect to a clean verification URL or render the status retrieved from
            the session.
        """
        session = request.state.session
        if request.queryParams:
            encrypted = request.queryParams.get("id")
            state = (
                await accounts.verifyEmail(encrypted)
                if isinstance(encrypted, str)
                else "invalid"
            )
            session.put(_VERIFICATION_STATE, state)
            return Inertia.redirect("/verify-email").withHeaders(
                {"Referrer-Policy": "no-referrer"},
            )
        state = session.get(_VERIFICATION_STATE, "invalid")
        session.forget(_VERIFICATION_STATE)
        return await Inertia.render("VerifyEmail", {"state": state})
