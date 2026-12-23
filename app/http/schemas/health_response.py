"""
Define the JSON payload returned by the example API endpoint.
"""

from orionis.schemas import Schema
from orionis.schemas.fields import Field
from orionis.schemas.metadata import Description, Examples


class HealthResponse(Schema):
    """
    Describe the message and status exposed to API clients.

    Attributes
    ----------
    message : str
        Human-readable description of the service state.
    status : str
        Service status reported to API clients.
    """

    message: Field[
        str,
        Description("Human-readable status message."),
        Examples(["Orionis API is working"]),
    ]
    status: Field[
        str,
        Description("Service status reported by the example endpoint."),
        Examples(["healthy"]),
    ]
