"""
Manage registration, email verification and credential updates.
"""

from typing import cast
from orionis.auth.identity.provider import ModelIdentityProvider
from orionis.hashing.contracts.hash_manager import IHashManager
from orionis.support.facades import DB
from orionis.support.facades.encrypter import Crypt
from app.models.user import User


class AccountService:
    """
    Apply account changes through the configured identity provider.
    """

    def __init__(
        self, identities: ModelIdentityProvider, hashing: IHashManager
    ) -> None:
        """
        Bind the identity provider and password hashing service.

        Parameters
        ----------
        identities : ModelIdentityProvider
            Provider that resolves the identity model and checks credentials.
        hashing : IHashManager
            Hash manager used to derive stored password hashes.

        Returns
        -------
        None
            Keep the configured services available for account operations.
        """
        self.identities = identities
        self.hashing = hashing

    async def register(self, name: str, email: str, password: str) -> User:
        """
        Create an inactive account in a database transaction.

        Parameters
        ----------
        name : str
            Display name to trim before storage.
        email : str
            Address to trim and lowercase before storage.
        password : str
            Validated password to hash before inserting the account.

        Returns
        -------
        User
            Return the committed identity ready for email verification.

        Raises
        ------
        RuntimeError
            If a model event prevents account creation.
        """
        model = self.identities.model()
        digest = await self.hashing.make(password)
        async with DB.transaction(model.connection):
            user = cast("User", model())
            user.name = name.strip()
            user.email = email.strip().lower()
            user.password = digest
            user.active = False
            if not await user.save():
                message = "Registration was cancelled by a model event."
                raise RuntimeError(message)
        return user

    async def verifyEmail(self, encrypted: str) -> str:
        """
        Activate the account identified by a verification link.

        Parameters
        ----------
        encrypted : str
            Encrypted account identifier from the email link.

        Returns
        -------
        str
            Report the outcome as verified, already_verified or invalid.
        """
        try:
            identifier = Crypt.decrypt(encrypted)
        except TypeError, ValueError, RuntimeError:
            return "invalid"
        user = cast("User | None", await self.identities.retrieveById(identifier))
        if user is None:
            return "invalid"
        if user.email_verified_at is not None:
            return "already_verified"
        user.active = True
        user.email_verified_at = user.freshTimestamp()
        return "verified" if await user.save() else "invalid"

    async def changePassword(self, user: User, current: str, password: str) -> bool:
        """
        Verify the current password and revoke persistent login on change.

        Parameters
        ----------
        user : User
            Authenticated account whose password will change.
        current : str
            Submitted password to check against the stored credentials.
        password : str
            Validated replacement password to hash.

        Returns
        -------
        bool
            Return True after saving the new hash or False if the current password
            is incorrect.

        Raises
        ------
        RuntimeError
            If a model event prevents the password update.
        """
        if not await self.identities.validateCredentials(
            identity=user,
            credentials={"password": current},
        ):
            return False
        user.password = await self.hashing.make(password)
        user.remember_token = None
        if not await user.save():
            message = "Password update was cancelled by a model event."
            raise RuntimeError(message)
        return True
