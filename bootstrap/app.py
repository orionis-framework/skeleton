"""
Bootstrap the example API, health check and interactive documentation.
"""

from pathlib import Path
from orionis import Application

app = Application(base_path=Path(__file__).resolve().parent.parent)

app.compile(
    path="storage/framework/bootstrap",
    invalidation_paths=[
        "app",
        "bootstrap",
        "config",
        "database/migrations",
        "routes",
        ".env",
    ],
)

app.withRouting(
    api="routes/api.py",
    health="/up",
    docs="/docs",
)

app.create()
