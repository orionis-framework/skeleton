"""Initialize the application administrator role and its permissions."""

from orionis.auth.authorization.registrar import PermissionRegistrar
from orionis.database.seeders.seeder import Seeder
from orionis.environment import Env
from orionis.support.facades import Hash
from app.models.user import User

class CreateAdminAuthorizationSeeder(Seeder):
    """Seed the admin role and optionally provision its first account."""

    __slots__ = ("__registrar",)

    def __init__(
        self,
        registrar: PermissionRegistrar,
    ) -> None:
        """
        Receive the authorization registrar from the container.

        Parameters
        ----------
        registrar : PermissionRegistrar [Dependency Injection]
            Service for creating roles, permissions, and associations.
        """
        self.__registrar = registrar

    async def run(self) -> None:
        """
        Create the admin role and its permissions.

        Set ``SEED_ADMIN_PASSWORD`` before the first seed run to also create
        the administrator account.

        Returns
        -------
        None
            Persist the authorization records and any requested account.
        """
        await self.__registrar.createRole("admin")
        await self.__registrar.createPermission("full_access")
        await self.__registrar.grantToRole("admin", "full_access")

        password = Env.get("SEED_ADMIN_PASSWORD")
        if not isinstance(password, str) or not password.strip():
            return

        administrator = await User.create({
            "name": "Orionis Admin",
            "email": "admin@example.com",
            "active": True,
            "password": await Hash.make(password),
        })
        await self.__registrar.assignRole(administrator, "admin")
