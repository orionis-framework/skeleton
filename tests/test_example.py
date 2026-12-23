"""
Demonstrate synchronous and asynchronous tests with Orionis services.
"""

from orionis.foundation.contracts.application import IApplication
from orionis.foundation.directory import Directory
from orionis.test import TestCase


class TestExample(TestCase):
    """
    Show how to inject and resolve services in a test case.
    """

    def testApplicationRoot(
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

    async def testResolveApplication(self, app: IApplication) -> None:
        """
        Resolve the application through the service container.

        Parameters
        ----------
        app : IApplication
            Application instance injected by the test runner.

        Returns
        -------
        None
            Verify that the container returns the injected instance.
        """
        resolved = await app.make(IApplication)
        self.assertIs(resolved, app)
