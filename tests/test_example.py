"""
Test dependency injection in the Orionis test runner.
"""

from orionis.foundation.contracts.application import IApplication
from orionis.foundation.directory import Directory
from orionis.test import TestCase


class TestExample(TestCase):
    """
    Compare project paths in synchronous and asynchronous test methods.
    """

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
        # Assert that the root path from app and directory are equal.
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
        # Assert that the root path from app and directory are equal.
        self.assertEqual(app.path("root"), directory.root())
