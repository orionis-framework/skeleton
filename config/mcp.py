"""
Configure browser access to the MCP server.
"""

from dataclasses import dataclass, field
from orionis.environment import Env
from orionis.mcp import McpConfig


@dataclass(frozen=True, slots=True, kw_only=True)
class BootstrapMcp(McpConfig):
    """
    Trust the Inspector by default and inherit the native MCP limits.

    Set request, response, pagination and subscription limits with the
    environment variables listed in ``.env.reference``.
    """

    # ----------------------------------------------------------------------------------
    # allowed_origins : list[str], optional
    # --- Trusted HTTP(S) browser origins. Uses CORS_ALLOW_ORIGINS or the Orionis
    # --- MCP Inspector origin below. Origins must not include a path or trailing slash.
    # --- An empty list rejects requests with an Origin header; requests without
    # --- an Origin header are accepted. Wildcards are not supported.
    # ----------------------------------------------------------------------------------
    allowed_origins: list[str] = field(
        default_factory=lambda: Env.get(
            "CORS_ALLOW_ORIGINS",
            ["https://inspector.orionis-framework.com"],
        ),
    )
