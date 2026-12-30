"""
Prepare verification and password recovery mail for browser accounts.
"""

from urllib.parse import urlencode
from orionis.auth.passwords.broker import PasswordBroker
from orionis.mail.contracts.manager import IMailManager
from orionis.mail.entities.content import Content
from orionis.support.facades.encrypter import Crypt
from orionis.support.facades.lang import Lang
from app.models.user import User
from app.services.account_origin import AccountOrigin


class AccountMailService:
    """
    Deliver account notifications through the configured Orionis mailer.
    """

    def __init__(self, mail: IMailManager, origin: AccountOrigin) -> None:
        """
        Bind the mail manager and trusted origin resolver.

        Parameters
        ----------
        mail : IMailManager
            Mail manager that delivers the application notifications.
        origin : AccountOrigin
            Resolver for the public origin used in account links.

        Returns
        -------
        None
            Retain the services used to compose and send account messages.
        """
        self.mail = mail
        self.origin = origin

    def _link(self, path: str, **params: str) -> str:
        """
        Build a private account link on the trusted application origin.

        Parameters
        ----------
        path : str
            Application route path beginning with a slash.
        **params : str
            Named query values to encode in the link.

        Returns
        -------
        str
            Return the absolute link with URL-encoded query parameters.
        """
        return f"{self.origin.resolve()}{path}?{urlencode(params)}"

    async def sendVerification(self, user: User) -> None:
        """
        Send an activation link containing the encrypted account identifier.

        Parameters
        ----------
        user : User
            Newly registered account awaiting email verification.

        Returns
        -------
        None
            Deliver the verification message to the address on the account.
        """
        identifier = Crypt.encrypt(str(user.getAuthIdentifier()))
        await (
            self.mail.to(user.email)
            .subject(Lang.get("Verify your email address"))
            .send(
                Content(
                    view="emails.verify-email",
                    data={
                        "user_name": user.name,
                        "verification_url": self._link("/verify-email", id=identifier),
                    },
                ),
            )
        )

    async def sendResetLink(self, email: str, broker: PasswordBroker) -> None:
        """
        Send a reset link when the password broker issues a token.

        Parameters
        ----------
        email : str
            Address supplied by the password recovery form.
        broker : PasswordBroker
            Service that checks eligibility and issues expiring reset tokens.

        Returns
        -------
        None
            Deliver the recovery message or skip delivery when no token is issued.
        """
        issued = await broker.issue(email)
        if issued is None:
            return
        user, token = issued
        await (
            self.mail.to(user.email)
            .subject(Lang.get("Reset your password"))
            .send(
                Content(
                    view="emails.reset-password",
                    data={
                        "user_name": user.name,
                        "reset_url": self._link(
                            "/reset-password", email=user.email, token=token
                        ),
                        "expires_minutes": broker.settings.expiration,
                    },
                ),
            )
        )

    async def sendConfirmation(self, email: str) -> None:
        """
        Notify the account owner after a successful password reset.

        Parameters
        ----------
        email : str
            Address stored on the account whose password was reset.

        Returns
        -------
        None
            Send a plain-text confirmation through the configured mailer.
        """
        await (
            self.mail.to(email)
            .subject(Lang.get("Your password was reset"))
            .raw(
                Lang.get(
                    "Your password has been reset. If you did not make this "
                    "change, contact support immediately.",
                ),
            )
        )
