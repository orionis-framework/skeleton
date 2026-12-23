"""
Customize how the application handles failures after startup.
"""

from typing import ClassVar
from orionis.failure.base import BaseExceptionHandler
from orionis.failure.entities import FailureContext, FailureHandling


class ExceptionHandler(BaseExceptionHandler):
    """
    Apply the application policy to runtime failures and failed results.
    """

    # Exceptions that should not be caught by the handler
    dont_catch: ClassVar[frozenset[type[BaseException]]] = frozenset()

    async def handleFailure(
        self,
        exception: BaseException,
        context: FailureContext,
    ) -> FailureHandling:
        """
        Resolve the handling plan for a runtime exception.

        Parameters
        ----------
        exception : BaseException
            Original exception reported after application startup.
        context : FailureContext
            Origin, execution phase and correlation data for this failure.

        Returns
        -------
        FailureHandling
            Plan for logging the failure and presenting it to the caller.

        Notes
        -----
        Keep incident state local to this call. The runtime logs the
        failure once and delegates presentation to the protocol handler.
        """
        return await super().handleFailure(exception, context)

    async def handleResult(
        self,
        value: object,
        context: FailureContext,
    ) -> FailureHandling | None:
        """
        Handle a failed result reported without an exception.

        Parameters
        ----------
        value : object
            Failed result supplied by the operation.
        context : FailureContext
            Origin, execution phase and correlation data for this result.

        Returns
        -------
        FailureHandling | None
            Optional handling plan. The default hook returns ``None``.
        """
        return await super().handleResult(value, context)
