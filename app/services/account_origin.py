"""
Resolve the public origin used in account verification and recovery mail.
"""

from ipaddress import ip_address
from urllib.parse import urlsplit, urlunsplit
from orionis.foundation.contracts.application import IApplication


class AccountOrigin:
    """
    Validate the configured origin independently of incoming Host headers.
    """

    __slots__ = ("_application",)

    def __init__(self, application: IApplication) -> None:
        """
        Bind the application that provides the account link settings.

        Parameters
        ----------
        application : IApplication
            Application with the loaded configuration.

        Returns
        -------
        None
            Retain the application to read the effective settings at resolution time.
        """
        self._application = application

    @staticmethod
    def _isLoopback(host: str) -> bool:
        """
        Recognize a loopback host without a DNS lookup.

        Parameters
        ----------
        host : str
            Hostname or IP address extracted from the configured origin.

        Returns
        -------
        bool
            Return True for localhost or a loopback IP address.
        """
        if host == "localhost":
            return True
        try:
            return ip_address(host).is_loopback
        except ValueError:
            return False

    def _developmentUrl(self) -> str:
        """
        Build the fallback URL for the development listener.

        Returns
        -------
        str
            Combine ``app.host`` and ``app.port`` into an HTTP origin, enclosing IPv6
            addresses in brackets.
        """
        host = str(self._application.config("app.host") or "127.0.0.1")
        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        port = self._application.config("app.port")
        return urlunsplit(("http", f"{host}:{port}", "", "", ""))

    def resolve(self) -> str:
        """
        Resolve the trusted origin for verification and recovery links.

        Returns
        -------
        str
            Return an HTTPS origin or a development HTTP loopback origin without a
            trailing slash.

        Raises
        ------
        ValueError
            If the configured address is missing or unsuitable for account links.
        """
        development = self._application.config("app.env") == "development"
        origin = self._application.config("app.url")
        if origin in (None, "") and development:
            origin = self._developmentUrl()
        message = "Configure APP_URL with HTTPS or a local development URL."
        if (
            not isinstance(origin, str)
            or not origin.isprintable()
            or " " in origin
            or "\\" in origin
        ):
            raise ValueError(message)

        parts = urlsplit(origin)
        if (
            not parts.hostname
            or parts.username is not None
            or parts.port == 0
            or parts.path not in ("", "/")
            or parts.query
            or parts.fragment
        ):
            raise ValueError(message)

        local_http = (
            development and parts.scheme == "http" and self._isLoopback(parts.hostname)
        )
        if parts.scheme != "https" and not local_http:
            raise ValueError(message)
        return urlunsplit((parts.scheme, parts.netloc, "", "", ""))
