"""
Configure outbound email delivery.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from orionis.environment import Env
from orionis.foundation.config.mail import (
    File,
    FromAddress,
    Mail,
    MailDriver,
    Mailers,
    Smtp,
)


def _default_mailer() -> MailDriver:
    """
    Select the file transport for development and SMTP otherwise.

    Returns
    -------
    MailDriver
        Default transport when MAIL_MAILER is absent.
    """
    environment = Env.get("APP_ENV", "development")
    if isinstance(environment, str) and environment.strip().casefold() == "development":
        return MailDriver.FILE
    return MailDriver.SMTP


@dataclass(frozen=True, kw_only=True)
class BootstrapMail(Mail):
    """
    Select the default mailer and define sender and transport settings.
    """

    # ----------------------------------------------------------------------------------
    # default : str | MailDriver, optional
    # --- The default mailer transport to use.
    # --- MAIL_MAILER overrides the default file transport in development
    # --- and the SMTP transport in other environments.
    # ----------------------------------------------------------------------------------
    default: str | MailDriver = field(
        default_factory=lambda: Env.get(
            "MAIL_MAILER",
            _default_mailer(),
        ),
    )

    # ----------------------------------------------------------------------------------
    # from_address : FromAddress | dict, optional
    # --- The global sender applied to every message that declares no From.
    # --- Defaults to noreply@example.test and APP_NAME for local delivery.
    # --- Set MAIL_FROM_ADDRESS and MAIL_FROM_NAME for the SMTP transport.
    # ----------------------------------------------------------------------------------
    from_address: FromAddress | dict = field(
        default_factory=lambda: FromAddress(
            address=Env.get("MAIL_FROM_ADDRESS", "noreply@example.test"),
            name=Env.get("MAIL_FROM_NAME", Env.get("APP_NAME", "Orionis")),
        ),
    )

    # ----------------------------------------------------------------------------------
    # mailers : Mailers | dict, optional
    # --- Collection of available mail transport configurations.
    # --- Configure each transport's environment keys and fallback values here.
    # ----------------------------------------------------------------------------------
    mailers: Mailers | dict = field(
        default_factory=lambda: Mailers(
            # --------------------------------------------------------------------------
            # smtp : Smtp, optional
            # --- SMTP mail transport configuration.
            # --- Uses environment variables or sensible defaults.
            # --------------------------------------------------------------------------
            smtp=Smtp(
                url=Env.get("MAIL_URL", ""),
                host=Env.get("MAIL_HOST", ""),
                port=Env.get("MAIL_PORT", 587),
                encryption=Env.get("MAIL_ENCRYPTION", "TLS"),
                username=Env.get("MAIL_USERNAME", ""),
                password=Env.get("MAIL_PASSWORD", ""),
                timeout=Env.get("MAIL_TIMEOUT", None),
            ),
            # --------------------------------------------------------------------------
            # file : File, optional
            # --- File mail transport configuration.
            # --- Stores emails in "storage/mail" directory by default.
            # --------------------------------------------------------------------------
            file=File(
                path=Env.get("MAIL_FILE_PATH", "storage/mail"),
            ),
        ),
    )
