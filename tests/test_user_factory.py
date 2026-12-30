"""
Test user creation with simulated model persistence.
"""

from secrets import token_urlsafe
from unittest.mock import AsyncMock, patch
from orionis.orm.factories import FactoryPersistenceException, Sequence
from orionis.test import TestCase
from app.models.user import User
from database.factories.user_factory import UserFactory


class TestUserFactory(TestCase):
    """
    Check batch credentials, explicit overrides and rejected saves.
    """

    async def testGeneratedCredentials(self) -> None:
        """
        Create two batches of inactive users with generated credentials.

        Returns
        -------
        None
            Verify one hash per batch and exclude passwords from serialized data.
        """
        factory = UserFactory().inactive()
        with (
            patch.object(User, "save", return_value=True),
            patch("database.factories.user_factory.Hash") as hashing,
        ):
            hashing.make = AsyncMock(side_effect=[token_urlsafe(), token_urlsafe()])
            users = await factory.count(2).create()
            other = await factory.count(1).create()

        self.assertEqual(hashing.make.await_count, 2)
        self.assertEqual(users[0].password, users[1].password)
        self.assertNotEqual(users[0].password, other.password)
        self.assertFalse(other.active)
        self.assertNotIn("password", other.toDict())

    async def testExplicitCredentials(self) -> None:
        """
        Supply password hashes through state, a sequence and a direct override.

        Returns
        -------
        None
            Check that each successive source overrides the preceding hash.
        """
        state, sequence, override = token_urlsafe(), token_urlsafe(), token_urlsafe()
        factory = UserFactory().state({"password": state})
        with patch.object(User, "save", return_value=True):
            self.assertEqual((await factory.create()).password, state)
            factory.sequence(Sequence({"password": sequence}))
            self.assertEqual((await factory.create()).password, sequence)
            generated = await factory.create(password=override)
            self.assertEqual(generated.password, override)

    async def testVeto(self) -> None:
        """
        Simulate a model that refuses to save a new user.

        Returns
        -------
        None
            Expect creation to fail while in-memory construction still succeeds.
        """
        factory = UserFactory()
        with (
            patch.object(User, "save", return_value=False),
            self.assertRaises(FactoryPersistenceException),  # noqa: PT027 - TestCase
        ):
            await factory.create(password=token_urlsafe())
        self.assertIsInstance(factory.make(), User)
