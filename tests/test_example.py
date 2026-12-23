"""
Test the services registered by the full application.
"""

from unittest.mock import patch
from orionis.console.contracts import ISchedule
from orionis.foundation.contracts.application import IApplication
from orionis.foundation.directory import Directory
from orionis.test import TestCase
from app.console.scheduler import Scheduler
from config.mcp import BootstrapMcp


class TestExample(TestCase):
    """
    Check the scheduler, route files, configuration and project root.
    """

    def testMcpBrowserOrigins(self) -> None:
        """
        Restrict browser access to explicitly configured MCP origins.

        Returns
        -------
        None
            Check the empty default and a trusted client configured by the operator.
        """
        settings: dict[str, list[str]] = {}
        with patch("config.mcp.Env") as env:
            env.get.side_effect = settings.get
            self.assertEqual(BootstrapMcp().allowed_origins, [])
            settings["CORS_ALLOW_ORIGINS"] = ["https://client.example"]
            self.assertEqual(
                BootstrapMcp().allowed_origins, settings["CORS_ALLOW_ORIGINS"]
            )

    async def testApplicationScheduler(
        self, app: IApplication, schedule: ISchedule
    ) -> None:
        """
        Load the application's task declarations into the scheduler.

        Parameters
        ----------
        app : IApplication
            Application instance supplied by the Orionis test runner.
        schedule : ISchedule
            Schedule registry supplied by the application container.

        Returns
        -------
        None
            Verify that the registered scheduler accepts the application registry.
        """
        scheduler = await app.getScheduler()
        self.assertIsInstance(scheduler, Scheduler)
        await scheduler.tasks(schedule)

    def testRouteFiles(self, app: IApplication) -> None:
        """
        Check the health endpoint and the registered route files.

        Parameters
        ----------
        app : IApplication
            Application with the routing settings loaded at startup.

        Returns
        -------
        None
            Verify that each route group resolves to an existing file.
        """
        self.assertEqual(app.routingPaths().get("health"), "/up")
        for group in ("web", "api", "console", "websocket", "ai"):
            paths = app.routingPaths(group)
            if not paths:
                self.fail(f"Missing route files for {group}.")
            for path in paths:
                self.assertTrue(path.is_file(), str(path))

    def testApplicationSettings(self, app: IApplication) -> None:
        """
        Check the application settings available to injected services.

        Parameters
        ----------
        app : IApplication
            Application configured by the bootstrap process.

        Returns
        -------
        None
            Verify that public origin and listener keys survive configuration loading.
        """
        settings = app.config("app")
        if not isinstance(settings, dict):
            self.fail("Expected the application settings to be a dictionary.")
        for key in ("env", "url", "host", "port"):
            self.assertIn(key, settings.keys())

    async def testAsyncMethod(
        self,
        app: IApplication,
        directory: Directory,
    ) -> None:
        """
        Resolve project paths in an asynchronous test.

        Parameters
        ----------
        app : IApplication
            Application instance supplied by the Orionis test runner.
        directory : Directory
            Directory service bound to the current project.

        Returns
        -------
        None
            Check that both services resolve the same project root.
        """
        self.assertEqual(app.path("root"), directory.root())

    def testSyncMethod(
        self,
        app: IApplication,
        directory: Directory,
    ) -> None:
        """
        Resolve project paths in a synchronous test.

        Parameters
        ----------
        app : IApplication
            Application instance supplied by the Orionis test runner.
        directory : Directory
            Directory service bound to the current project.

        Returns
        -------
        None
            Check that both services resolve the same project root.
        """
        self.assertEqual(app.path("root"), directory.root())
