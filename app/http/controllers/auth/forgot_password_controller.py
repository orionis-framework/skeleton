"""
Coordinate the Inertia password recovery and reset forms.
"""

from secrets import token_urlsafe
from orionis.auth.passwords.broker import PasswordBroker
from orionis.background.task import BackgroundTask
from orionis.failure.runtime import capture
from orionis.http import Response
from orionis.http.base import BaseController
from orionis.http.request import Request
from orionis.schemas.validator import Schema as Validator
from orionis.support.facades import Inertia, Lang
from app.http.schemas.auth.forgot_password import ForgotPasswordSchema
from app.http.schemas.auth.reset_password import ResetPasswordSchema
from app.services.account_mail_service import AccountMailService

_RESET = "/reset-password"
_PENDING = "account.reset"
_MAX_EMAIL = 255
_TOKEN_LENGTH = 43


class ForgotPasswordController(BaseController):
    """
    Bind single-use reset links to the browser session.
    """

    async def index(self) -> Response:
        """
        Display the password recovery form.

        Returns
        -------
        Response
            Return the ForgotPassword component for guests.
        """
        return await Inertia.render("ForgotPassword")

    def sendResetLinkEmail(
        self,
        mail: AccountMailService,
        payload: ForgotPasswordSchema,
        broker: PasswordBroker,
    ) -> Response:
        """
        Schedule password recovery without revealing account existence.

        Parameters
        ----------
        mail : AccountMailService
            Service that sends the recovery message in the background.
        payload : ForgotPasswordSchema
            Validated email address from the recovery form.
        broker : PasswordBroker
            Service that issues reset tokens to eligible accounts.

        Returns
        -------
        Response
            Redirect to the recovery form with the same notice for every address.
        """
        notice = Lang.get(
            "If an account exists for this email, we will send a reset link."
        )
        return (
            Inertia.flash("notice", notice)
            .redirect("/forgot-password")
            .withBackground(
                BackgroundTask(mail.sendResetLink, payload.email, broker),
            )
        )

    async def showResetForm(
        self,
        request: Request,
        broker: PasswordBroker,
    ) -> Response:
        """
        Exchange a valid reset link for a session-bound form challenge.

        Parameters
        ----------
        request : Request
            Request carrying the link parameters and current session.
        broker : PasswordBroker
            Service that validates the reset token without consuming it.

        Returns
        -------
        Response
            Redirect to a URL without the query or render the form with its validity
            and challenge.
        """
        session = request.state.session
        params = request.queryParams
        if "token" in params or "email" in params:
            session.forget(_PENDING)
            email = params.get("email")
            token = params.get("token")
            if (
                isinstance(email, str)
                and len(email) <= _MAX_EMAIL
                and isinstance(token, str)
                and len(token) == _TOKEN_LENGTH
                and await broker.valid(email, token)
            ):
                session.put(
                    _PENDING,
                    {
                        "email": email,
                        "token": token,
                        "challenge": token_urlsafe(24),
                    },
                )
            return Inertia.redirect(_RESET).withHeaders(
                {"Referrer-Policy": "no-referrer"}
            )

        pending = session.get(_PENDING)
        if pending and not await broker.valid(pending["email"], pending["token"]):
            session.forget(_PENDING)
            pending = None
        return await Inertia.render(
            "ResetPassword",
            {
                "valid": bool(pending),
                "challenge": pending["challenge"] if pending else "",
            },
        )

    async def resetPassword(
        self,
        mail: AccountMailService,
        request: Request,
        broker: PasswordBroker,
    ) -> Response:
        """
        Match the form challenge and redeem the pending reset token.

        Parameters
        ----------
        mail : AccountMailService
            Service that confirms the completed reset by email.
        request : Request
            Request containing the form data and pending session record.
        broker : PasswordBroker
            Service that consumes the token and updates the account password.

        Returns
        -------
        Response
            Redirect to login after a successful reset or back to the reset form if
            the request fails.
        """
        session = request.state.session
        pending = session.get(_PENDING)
        data = await request.data()
        if (
            not pending
            or not isinstance(data, dict)
            or data.get("challenge") != pending["challenge"]
        ):
            message = Lang.get("This password reset link is invalid or expired.")
            return Inertia.withErrors({"password": message}).redirect(_RESET)

        email, token = pending["email"], pending["token"]
        payload = await Validator.validate(
            {
                "email": email,
                "token": token,
                "password": data.get("password"),
                "password_confirmation": data.get("password_confirmation"),
            },
            ResetPasswordSchema,
        )
        try:
            user = await broker.reset(email, token, payload.password)
        except Exception as error:
            await capture(error, flow="http", phase="password.reset")
            message = Lang.get("The password could not be updated. Please try again.")
            return Inertia.withErrors({"password": message}).redirect(_RESET)
        session.forget(_PENDING)
        if user is None:
            return Inertia.redirect(_RESET)
        notice = Lang.get("Your password has been reset. Please log in.")
        return (
            Inertia.flash("notice", notice)
            .redirect("/login")
            .withBackground(
                BackgroundTask(mail.sendConfirmation, user.email),
            )
        )
