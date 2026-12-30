"""
Expose the example health response under the API prefix.
"""

from orionis.support.facades import Route
from app.http.controllers.home_controller import HomeController

Route.group(
    prefix="/api",
    routes=[
        Route.get("/example", [HomeController, "health"])
        .name("api.example")
        .document(
            summary="Get the example API status",
            description="Return a fixed status message without querying a database.",
            tags=("Status",),
            visibility="public",
            security=(),
        ),
    ],
)
