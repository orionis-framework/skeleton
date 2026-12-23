"""
Bootstrap console commands, queue workers and the application scheduler.
"""

from pathlib import Path
from orionis import Application
from app.console.scheduler import Scheduler

app = Application(base_path=Path(__file__).resolve().parent.parent)

app.compile(
    path="storage/framework/bootstrap",
    invalidation_paths=[
        "app",
        "bootstrap",
        "config",
        "database/migrations",
        ".env",
    ],
)

app.withScheduler(Scheduler)
app.create()
