"""
Configure the application service container.
"""

from orionis.container.providers import ServiceProvider


class AppServiceProvider(ServiceProvider):
    """
    Define the service registration and startup hooks for the application.
    """

    def register(self) -> None:
        """
        Register application services in the dependency container.

        Returns
        -------
        None
            Leave the container unchanged until bindings are added here.
        """
        # Register application-specific services here.

    async def boot(self) -> None:
        """
        Initialize application services after registration.

        Returns
        -------
        None
            Perform no additional startup work by default.
        """
        # Perform any asynchronous bootstrapping tasks here.
