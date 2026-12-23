"""
Configure recurring commands and scheduler lifecycle callbacks.
"""

from orionis.console.base import BaseScheduler
from orionis.console.contracts import ISchedule
from orionis.console.entities import SchedulerEvent


class Scheduler(BaseScheduler):
    """
    Define the application schedule and its lifecycle hooks.
    """

    async def tasks(
        self,
        schedule: ISchedule,
    ) -> None:
        """
        Register recurring commands for the application.

        Parameters
        ----------
        schedule : ISchedule
            Registry for commands and their execution intervals.

        Returns
        -------
        None
            Leave the schedule empty until commands are added here.
        """
        # ...

    async def onStarted(self, event: SchedulerEvent) -> None:
        """
        Handle scheduler startup notifications.

        Parameters
        ----------
        event : SchedulerEvent
            Notification emitted when the scheduler starts.

        Returns
        -------
        None
            Forward the event to the inherited startup hook.
        """
        await super().onStarted(event)

    async def onPaused(self, event: SchedulerEvent) -> None:
        """
        Handle scheduler pause notifications.

        Parameters
        ----------
        event : SchedulerEvent
            Notification emitted when the scheduler pauses.

        Returns
        -------
        None
            Forward the event to the inherited pause hook.
        """
        await super().onPaused(event)

    async def onResumed(self, event: SchedulerEvent) -> None:
        """
        Handle scheduler resume notifications.

        Parameters
        ----------
        event : SchedulerEvent
            Notification emitted when the scheduler resumes.

        Returns
        -------
        None
            Forward the event to the inherited resume hook.
        """
        await super().onResumed(event)

    async def onShutdown(self, event: SchedulerEvent) -> None:
        """
        Handle scheduler shutdown notifications.

        Parameters
        ----------
        event : SchedulerEvent
            Notification emitted when the scheduler shuts down.

        Returns
        -------
        None
            Forward the event to the inherited shutdown hook.
        """
        await super().onShutdown(event)
