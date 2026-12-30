"""
Verify administrator seed validation without accessing the database.
"""

from secrets import token_hex
from unittest.mock import AsyncMock, Mock, patch
from orionis.test import TestCase
from database.seeders import s20260111000000_users_seeder as seed


class TestAdminSeeder(TestCase):
    """
    Check optional administrator creation and password requirements.
    """

    async def testInvalidPasswordPreventsWrites(self) -> None:
        """
        Reject invalid administrator passwords before modifying permissions.

        Returns
        -------
        None
            Check that no role, permission or account is written.
        """
        registrar = AsyncMock()
        hashing = AsyncMock()
        seeder = seed.CreateAdminAuthorizationSeeder(registrar, hashing)
        with patch.object(seed, "Env") as env:
            for value in (True, " " * 8, "a" * 12, "Aa1" + "x" * 1022):
                env.get.return_value = value
                with self.assertRaises(ValueError):  # noqa: PT027 - Orionis TestCase
                    await seeder.run()
        self.assertEqual(registrar.method_calls, [])
        hashing.make.assert_not_awaited()

    async def testRoleWithoutAccount(self) -> None:
        """
        Seed only permissions if no administrator password was configured.

        Returns
        -------
        None
            Verify the role grant and the absence of an administrator.
        """
        registrar = AsyncMock()
        hashing = AsyncMock()
        with patch.object(seed, "Env") as env:
            env.get.return_value = None
            await seed.CreateAdminAuthorizationSeeder(registrar, hashing).run()
        registrar.grantToRole.assert_awaited_once_with("admin", "full_access")
        registrar.assignRole.assert_not_awaited()
        hashing.make.assert_not_awaited()

    async def testAccountRequiresSuccessfulSave(self) -> None:
        """
        Withhold the administrator role when a model event vetoes the save.

        Returns
        -------
        None
            Verify hashing and the absence of a role assignment after a veto.
        """
        registrar = AsyncMock()
        hashing = AsyncMock()
        account = Mock(save=AsyncMock(return_value=False))
        with (
            patch.object(seed, "Env") as env,
            patch.object(seed, "User", return_value=account),
            self.assertRaises(RuntimeError),  # noqa: PT027 - Orionis TestCase
        ):
            env.get.return_value = "Aa1" + token_hex()
            await seed.CreateAdminAuthorizationSeeder(registrar, hashing).run()
        hashing.make.assert_awaited_once()
        account.save.assert_awaited_once()
        registrar.assignRole.assert_not_awaited()
