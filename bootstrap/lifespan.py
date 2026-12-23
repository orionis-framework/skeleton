"""
Register startup and shutdown hooks for the application runtimes.
"""

from orionis.foundation.contracts.application import IApplication
from orionis.foundation.enums.lifespan import Lifespan
from orionis.foundation.enums.runtimes import Runtime


async def on_startup() -> None:
    """
    Prepare resources shared by all application runtimes.

    Returns
    -------
    None
        Leave shared startup unchanged until initialization is added.
    """
    # Add application startup behavior here.


async def on_shutdown() -> None:
    """
    Release resources shared by all application runtimes.

    Returns
    -------
    None
        Leave shared shutdown unchanged until cleanup is added.
    """
    # Add application shutdown behavior here.


async def on_startup_cli() -> None:
    """
    Prepare resources before a CLI command runs.

    Returns
    -------
    None
        Reserve this hook for command-specific initialization.
    """
    # Add CLI startup behavior here.


async def on_shutdown_cli() -> None:
    """
    Release resources when the CLI runtime stops.

    Returns
    -------
    None
        Reserve this hook for command-specific cleanup.
    """
    # Add CLI shutdown behavior here.


async def on_startup_http() -> None:
    """
    Prepare resources when the HTTP runtime starts.

    Returns
    -------
    None
        Reserve this hook for HTTP initialization.
    """
    # Add HTTP startup behavior here.


async def on_shutdown_http() -> None:
    """
    Release resources when the HTTP runtime stops.

    Returns
    -------
    None
        Reserve this hook for HTTP cleanup.
    """
    # Add HTTP shutdown behavior here.


def register_lifespan_callbacks(app: IApplication) -> None:
    """
    Register application and runtime lifecycle hooks.

    Parameters
    ----------
    app : IApplication
        Application that dispatches startup and shutdown events.

    Returns
    -------
    None
        Attach the shared hooks before the runtime-specific hooks.
    """
    # Register generic callbacks before the runtime-specific callbacks.
    app.on(Lifespan.STARTUP, on_startup)
    app.on(Lifespan.SHUTDOWN, on_shutdown)
    app.on(Lifespan.STARTUP, on_startup_cli, runtime=Runtime.CLI)
    app.on(Lifespan.SHUTDOWN, on_shutdown_cli, runtime=Runtime.CLI)
    app.on(Lifespan.STARTUP, on_startup_http, runtime=Runtime.HTTP)
    app.on(Lifespan.SHUTDOWN, on_shutdown_http, runtime=Runtime.HTTP)
