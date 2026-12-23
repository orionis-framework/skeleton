"""
Bootstrap WebSocket routes, realtime hubs and the HTTP health endpoint.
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
        "routes",
        ".env",
    ],
)

app.withRouting(
    websocket="routes/websocket.py",
    health="/up",
)

app.create()
