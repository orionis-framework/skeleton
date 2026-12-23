"""
Bootstrap the MCP server and its HTTP health endpoint.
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
    ai="routes/ai.py",
    health="/up",
)

app.create()
