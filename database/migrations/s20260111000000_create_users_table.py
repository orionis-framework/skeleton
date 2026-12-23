"""
Define the migration for the initial users table.
"""

from orionis.database import Migration
from orionis.support.facades import Schema
from database.schemas.users_v1 import USERS_V1


class CreateUsersTable(Migration):
    """
    Manage the initial version of the users table.
    """

    async def up(self) -> None:
        """
        Create the users table from the first schema definition.

        Returns
        -------
        None
            Apply the columns and constraints declared in ``USERS_V1``.
        """
        await Schema.createFromDefinition(USERS_V1)

    async def down(self) -> None:
        """
        Roll back the initial users migration.

        Returns
        -------
        None
            Drop the users table and its data.
        """
        await Schema.drop(USERS_V1.name)
