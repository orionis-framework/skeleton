"""
Test the Inertia account workflow with isolated authentication and mail services.
"""

from contextlib import asynccontextmanager
from secrets import token_urlsafe
from types import SimpleNamespace
from typing import TYPE_CHECKING
from unittest.mock import AsyncMock, Mock
from urllib.parse import parse_qs, urlsplit
from orionis.container.context.manager import ScopeManager
from orionis.support.facades import Inertia
from orionis.test import TestCase
from app.http.controllers.auth.forgot_password_controller import (
    ForgotPasswordController,
)
from app.http.controllers.auth.login_controller import LoginController
from app.http.schemas.auth.login import LoginSchema
from app.http.shared import AccountProps
from app.services.account_mail_service import AccountMailService
from app.services.account_service import AccountService

if TYPE_CHECKING:
    from collections.abc import AsyncIterator

_EMAIL = "member@example.test"


@asynccontextmanager
async def _page_visit() -> AsyncIterator[Mock]:
    """
    Bind a renderer to the Inertia facade for one page request.

    Yields
    ------
    Mock
        Request-local renderer used to inspect page and redirect operations.
    """
    service = Inertia.getFacadeAccessor()
    renderer = Mock(spec_set=service)
    async with ScopeManager() as scope:
        scope[service] = renderer
        yield renderer


class TestAccounts(TestCase):
    """
    Check shared identity data, session access and password recovery.
    """

    async def testPublicAccountFields(self) -> None:
        """
        Inspect the identity shared with authenticated Inertia pages.

        Returns
        -------
        None
            Limit page data to name, email, verification and admin access.
        """
        auth = Mock()
        auth.user.return_value = SimpleNamespace(
            name="Test Member",
            email=_EMAIL,
            password=token_urlsafe(),
            remember_token=token_urlsafe(),
            email_verified_at=None,
        )
        auth.can = AsyncMock(return_value=False)
        props = await AccountProps(auth, Mock()).props(Mock())
        self.assertEqual(
            props["user"].value,
            {
                "name": "Test Member",
                "email": _EMAIL,
                "verified": False,
                "canAdmin": False,
            },
        )
        auth.can.assert_awaited_once_with("full_access")

    async def testGuestPropertiesAvoidPermissionLookups(self) -> None:
        """
        Resolve shared page properties for a guest.

        Returns
        -------
        None
            Check that the user value is empty and no permission lookup occurs.
        """
        auth = Mock()
        auth.user.return_value = None
        props = await AccountProps(auth, Mock()).props(Mock())
        self.assertIsNone(props["user"].value)
        auth.can.assert_not_called()

    async def testSignInUsesTheSessionGuard(self) -> None:
        """
        Submit valid login credentials with and without persistent sign-in.

        Returns
        -------
        None
            Verify the guard arguments and the redirect to the configured home page.
        """
        auth = Mock(attempt=AsyncMock(return_value=True))
        app = Mock()
        app.config.return_value = "/home"
        for remember in (None, "on"):
            payload = LoginSchema(
                email=_EMAIL, password=token_urlsafe(), remember=remember
            )
            async with _page_visit() as renderer:
                await LoginController().login(payload, auth, app)
            auth.attempt.assert_awaited_with(
                {"email": _EMAIL, "password": payload.password},
                remember=remember == "on",
            )
            renderer.redirect.assert_called_once_with("/home")

    async def testInvalidCredentialsAreNotFlashed(self) -> None:
        """
        Exercise a failed sign-in without flashing the supplied password.

        Returns
        -------
        None
            Check for a safe email error and a redirect to the login form.
        """
        auth = Mock(attempt=AsyncMock(return_value=False))
        payload = LoginSchema(email=_EMAIL, password=token_urlsafe())
        async with _page_visit() as renderer:
            await LoginController().login(payload, auth, Mock())
        errors = renderer.withErrors.call_args.args[0]
        self.assertEqual(list(errors), ["email"])
        self.assertNotIn(payload.password, errors["email"])
        renderer.flash.assert_not_called()
        renderer.withErrors.return_value.redirect.assert_called_once_with("/login")

    async def testSignOutEndsTheSession(self) -> None:
        """
        Sign out the current user and redirect to the public page.

        Returns
        -------
        None
            Verify session invalidation and the public redirect.
        """
        auth = Mock(logout=AsyncMock())
        async with _page_visit() as renderer:
            await LoginController().logout(auth)
        auth.logout.assert_awaited_once_with()
        renderer.redirect.assert_called_once_with("/")

    async def testExpiredResetClearsThePendingChallenge(self) -> None:
        """
        Recheck a staged reset link before displaying the form.

        Returns
        -------
        None
            Verify expired credentials are discarded without disclosing them.
        """
        request = Mock(queryParams={})
        request.state.session.get.return_value = {
            "email": _EMAIL,
            "token": token_urlsafe(32),
            "challenge": token_urlsafe(24),
        }
        broker = Mock(valid=AsyncMock(return_value=False))
        async with _page_visit() as renderer:
            await ForgotPasswordController().showResetForm(request, broker)
        request.state.session.forget.assert_called_once_with("account.reset")
        renderer.render.assert_awaited_once_with(
            "ResetPassword", {"valid": False, "challenge": ""}
        )

    async def testRecoveryDoesNotExposeTheEmailToken(self) -> None:
        """
        Follow a password reset link through its redirect to the form.

        Returns
        -------
        None
            Verify that the form challenge differs from the emailed token.
        """
        token = token_urlsafe(32)
        request = Mock(queryParams={"email": _EMAIL, "token": token})
        broker = Mock(valid=AsyncMock(return_value=True))
        async with _page_visit() as link:
            await ForgotPasswordController().showResetForm(request, broker)
        link.redirect.assert_called_once_with("/reset-password")
        link.render.assert_not_awaited()
        pending = request.state.session.put.call_args.args[1]
        request.state.session.get.return_value = pending
        request.queryParams = {}
        async with _page_visit() as form:
            await ForgotPasswordController().showResetForm(request, broker)
        self.assertNotEqual(pending["challenge"], token)
        form.render.assert_awaited_once_with(
            "ResetPassword",
            {"valid": True, "challenge": pending["challenge"]},
        )

    async def testStaleResetTabCannotChangeTheAccount(self) -> None:
        """
        Submit a reset challenge from a stale browser tab.

        Returns
        -------
        None
            Check that the form redirect bypasses the password reset broker.
        """
        request = Mock(data=AsyncMock(return_value={"challenge": token_urlsafe()}))
        request.state.session.get.return_value = {"challenge": token_urlsafe()}
        broker = Mock(reset=AsyncMock())
        async with _page_visit() as renderer:
            await ForgotPasswordController().resetPassword(Mock(), request, broker)
        broker.reset.assert_not_awaited()
        renderer.withErrors.return_value.redirect.assert_called_once_with(
            "/reset-password"
        )

    async def testResetMailUsesTheConfiguredOrigin(self) -> None:
        """
        Inspect the password reset link prepared for delivery.

        Returns
        -------
        None
            Verify the trusted host, reset path and decoded query parameters.
        """
        user = SimpleNamespace(email="a+b@example.test", name="Test Member")
        token = token_urlsafe(32)
        broker = Mock(issue=AsyncMock(return_value=(user, token)))
        broker.settings.expiration = 30
        origin = Mock()
        origin.resolve.return_value = "https://accounts.example.test"
        mail = Mock()
        send = AsyncMock()
        mail.to.return_value.subject.return_value.send = send
        await AccountMailService(mail, origin).sendResetLink(user.email, broker)
        url = urlsplit(send.call_args.args[0].data["reset_url"])
        self.assertEqual(url.netloc, "accounts.example.test")
        self.assertEqual(url.path, "/reset-password")
        self.assertEqual(parse_qs(url.query), {"email": [user.email], "token": [token]})

    async def testRejectedPasswordCannotChangePersistentLogin(self) -> None:
        """
        Reject a password change when the current password is invalid.

        Returns
        -------
        None
            Preserve the login token and skip password hashing and persistence.
        """
        identities = Mock(validateCredentials=AsyncMock(return_value=False))
        hashing = Mock(make=AsyncMock())
        account = Mock(save=AsyncMock(), remember_token=token_urlsafe())
        original = account.remember_token
        changed = await AccountService(identities, hashing).changePassword(
            account,
            token_urlsafe(),
            token_urlsafe(),
        )
        self.assertFalse(changed)
        self.assertEqual(account.remember_token, original)
        hashing.make.assert_not_awaited()
        account.save.assert_not_awaited()

    async def testPasswordChangeRevokesPersistentLogin(self) -> None:
        """
        Change the password after successful credential verification.

        Returns
        -------
        None
            Check that one save stores the new hash and clears the login token.
        """
        identities = Mock(validateCredentials=AsyncMock(return_value=True))
        hashing = Mock(make=AsyncMock(return_value=token_urlsafe()))
        account = Mock(
            save=AsyncMock(return_value=True), remember_token=token_urlsafe()
        )
        new = token_urlsafe()
        changed = await AccountService(identities, hashing).changePassword(
            account,
            token_urlsafe(),
            new,
        )
        self.assertTrue(changed)
        hashing.make.assert_awaited_once_with(new)
        self.assertEqual(account.password, hashing.make.return_value)
        self.assertIsNone(account.remember_token)
        account.save.assert_awaited_once_with()
