"""
Configure the schedule for the example queue producer.
"""

from orionis.console.base import BaseScheduler
from orionis.console.contracts import ISchedule


class Scheduler(BaseScheduler):
    """
    Schedule the example producer independently of the queue worker.
    """

    async def tasks(self, schedule: ISchedule) -> None:
        """
        Schedule the example command to enqueue a message every minute.

        Parameters
        ----------
        schedule : ISchedule
            Registry for the application's recurring commands.

        Returns
        -------
        None
            Register the producer with the configured concurrency policy.
        """
        schedule.command(
            signature="app:dispatch-example",
            purpose="Enqueue the example worker message",
        ).everyMinutes(1)
