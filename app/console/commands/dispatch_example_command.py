"""
Define the console command that dispatches an example queue job.
"""

from typing import ClassVar, cast
from orionis.console import Argument
from orionis.console.base import BaseCommand
from orionis.support.facades import Queue
from app.jobs.log_message_job import LogMessageJob


class DispatchExampleCommand(BaseCommand):
    """
    Submit an example job for a separate queue worker.
    """

    __slots__ = ()

    signature: str = "app:dispatch-example"

    description: str = "Dispatch a message to the configured job queue."

    arguments: ClassVar[list[Argument]] = [
        Argument(
            name_or_flags="--message",
            type_=str,
            default="Hello from Orionis worker.",
            help="Message to log when the queue worker processes the job.",
        ),
    ]

    # Orionis inspects each concrete command for the services it needs.
    async def handle(self) -> None:  # pyright: ignore[reportIncompatibleMethodOverride]
        """
        Enqueue the supplied message for the worker to log.

        Returns
        -------
        None
            Display the job identifier after successful dispatch.
        """
        message = cast("str", self.getArgument("message"))
        identifier = await Queue.dispatch(LogMessageJob(message))
        self.success(f"Dispatched job {identifier}.")
