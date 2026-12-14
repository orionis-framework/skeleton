from orionis.foundation.contracts.application import IApplication
from orionis.foundation.directory import Directory
from orionis.queues.contracts.serializer import IJobSerializer
from orionis.test import TestCase
from app.jobs.log_message_job import LogMessageJob

class TestExample(TestCase):

    def testJobRoundTrip(self, serializer: IJobSerializer) -> None:
        """
        Restore the registered example job from its serialized payload.

        Parameters
        ----------
        serializer : IJobSerializer
            Job serializer resolved from the application container.

        Returns
        -------
        None
            Check that serialization preserves the job type and message.
        """
        job = LogMessageJob("message from the producer")
        identity, payload = serializer.encode(job)
        restored = serializer.decode(identity, payload)
        self.assertIsInstance(restored, LogMessageJob)
        self.assertEqual(restored.message, job.message)

    async def testAsyncMethod(
        self,
        app: IApplication,
        directory: Directory,
    ) -> None:
        """
        Verify that the application's root path matches the directory's root.

        Parameters
        ----------
        app : IApplication
            The application instance to test.
        directory : Directory
            The directory service to compare.

        Returns
        -------
        None
            Check the root paths resolved by both services.
        """
        self.assertEqual(app.path("root"), directory.root())

    def testSyncMethod(
        self,
        app: IApplication,
        directory: Directory,
    ) -> None:
        """
        Verify that the application's root path matches the directory's root.

        Parameters
        ----------
        app : IApplication
            The application instance to test.
        directory : Directory
            The directory service to compare.

        Returns
        -------
        None
            Check the root paths resolved by both services.
        """
        self.assertEqual(app.path("root"), directory.root())
