"""
Seed the administrator role and its permissions.
"""

from orionis.auth.authorization.registrar import PermissionRegistrar
from orionis.database.seeders.seeder import Seeder
from orionis.environment import Env
from orionis.hashing.contracts.hash_manager import IHashManager
from orionis.schemas.constraints import StrongPassword
from app.models.user import User

_MAX_PASSWORD_LENGTH = 1024


class CreateAdminAuthorizationSeeder(Seeder):
    """
    Grant full access to the admin role and optionally create an account.
    """

    __slots__ = ("__hashing", "__registrar")

    def __init__(
        self,
        registrar: PermissionRegistrar,
        hashing: IHashManager,
    ) -> None:
        """
        Initialize the seeder with authorization and password services.

        Parameters
        ----------
        registrar : PermissionRegistrar
            Service for managing roles and permission grants.
        hashing : IHashManager
            Service for hashing the initial administrator password.

        Returns
        -------
        None
            Store both services for the seed operation.
        """
        self.__registrar = registrar
        self.__hashing = hashing

    async def run(self) -> None:
        """
        Create the ``admin`` role and grant it the ``full_access`` permission.

        Set ``SEED_ADMIN_PASSWORD`` to a nonblank value before the first run
        to create an administrator and assign the role.

        Returns
        -------
        None
            Persist the role, permission and any requested administrator.

        Raises
        ------
        ValueError
            If the requested password violates the account password policy.
        RuntimeError
            If a model event prevents saving the administrator.
        """
        password = Env.get("SEED_ADMIN_PASSWORD")
        if (
            password is not None
            and password != ""
            and (
                not isinstance(password, str)
                or len(password) > _MAX_PASSWORD_LENGTH
                or not await StrongPassword().enforce("password", password, self)
            )
        ):
            message = (
                "SEED_ADMIN_PASSWORD must have 8 to 1024 characters, including "
                "an uppercase letter, a lowercase letter and a digit."
            )
            raise ValueError(message)

        await self.__registrar.createRole("admin")
        await self.__registrar.createPermission("full_access")
        await self.__registrar.grantToRole("admin", "full_access")

        if not password:
            return

        administrator = User(
            {
                "name": "Orionis Admin",
                "email": "admin@example.com",
                "active": True,
                "password": await self.__hashing.make(password),
            }
        )
        if not await administrator.save():
            message = "Administrator creation was vetoed."
            raise RuntimeError(message)
        await self.__registrar.assignRole(administrator, "admin")
