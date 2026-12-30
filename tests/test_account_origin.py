"""
Test how the application builds trusted origins for account links.
"""

from unittest.mock import Mock
from orionis.foundation.contracts.application import IApplication
from orionis.test import TestCase
from app.services.account_origin import AccountOrigin


class TestAccountOrigin(TestCase):
    """
    Check configured HTTPS origins and the development loopback fallback.
    """

    def testHttpsOrigin(self) -> None:
        """
        Resolve a production HTTPS origin with a custom port.

        Returns
        -------
        None
            Check that the port survives removal of the trailing slash.
        """
        settings = {"app.env": "production", "app.url": "https://app.example:8443/"}
        app = Mock(spec=IApplication)
        app.config.side_effect = settings.get
        self.assertEqual(AccountOrigin(app).resolve(), "https://app.example:8443")

    def testDevelopmentFallback(self) -> None:
        """
        Derive the development origin from the configured listener.

        Returns
        -------
        None
            Verify loopback defaults, IPv6 formatting and rejection of remote hosts.
        """
        settings = {"app.env": "development", "app.port": 8000}
        app = Mock(spec=IApplication)
        app.config.side_effect = settings.get
        origin = AccountOrigin(app)
        self.assertEqual(origin.resolve(), "http://127.0.0.1:8000")
        settings.update({"app.host": "::1", "app.port": 8123})
        self.assertEqual(origin.resolve(), "http://[::1]:8123")
        settings["app.host"] = "example.org"
        with self.assertRaises(ValueError):  # noqa: PT027 - Orionis TestCase
            origin.resolve()

    def testUnsafeOrigins(self) -> None:
        """
        Reject missing or unsafe production origins.

        Returns
        -------
        None
            Expect invalid schemes, user information, paths, queries, fragments
            and invalid ports to be rejected.
        """
        settings = {"app.env": "production"}
        app = Mock(spec=IApplication)
        app.config.side_effect = settings.get
        origin = AccountOrigin(app)
        for url in (
            None,
            "",
            "http://127.0.0.1:8000",
            "https://user@example.org",
            "https://example.org/path",
            "https://example.org?key=value",
            "https://example.org#fragment",
            "https://example.org:0",
            "https://example.org:99999",
            "https://example.org\\path",
            "https://example.org\n",
        ):
            settings["app.url"] = url
            with self.assertRaises(ValueError):  # noqa: PT027 - Orionis TestCase
                origin.resolve()
