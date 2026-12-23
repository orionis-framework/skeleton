"""
Configure durable job dispatch for the worker.
"""

from dataclasses import dataclass, field
from typing import cast
from orionis.environment import Env
from orionis.foundation.config.queue import Drivers, Queue


@dataclass(frozen=True, kw_only=True, slots=True)
class BootstrapQueue(Queue):
    """
    Use the database queue by default for cross-process dispatch.

    Inherit connection, failure storage and worker settings from Orionis.
    See ``.env.reference`` for queue names, reservation times and retry limits.
    """

    # ----------------------------------------------------------------------------------
    # default : str, optional
    # --- Read QUEUE_CONNECTION or use the database queue. A separate worker can
    # --- consume database and Redis jobs. The sync driver runs jobs inline.
    # ----------------------------------------------------------------------------------
    default: str = field(
        default_factory=lambda: cast(
            "str", Env.get("QUEUE_CONNECTION", Drivers.DATABASE)
        ),
    )
