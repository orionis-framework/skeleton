"""
Configure HTTP and WebSocket connections.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from orionis.environment import Env
from orionis.foundation.config.http import (
    HTTP,
    HTTPProxies,
    HTTPRateLimit,
    HTTPSecurity,
    HTTPWebSocket,
    Redis,
)


@dataclass(frozen=True, kw_only=True)
class BootstrapHTTP(HTTP):
    """
    Set connection limits, trusted proxies and WebSocket origins.
    """

    # ----------------------------------------------------------------------------------
    # monitor_disconnects : bool, optional
    # --- Enable request cancellation when the client disconnects.
    # ----------------------------------------------------------------------------------
    monitor_disconnects: bool = field(
        default_factory=lambda: Env.get("HTTP_MONITOR_DISCONNECTS", False),
    )

    # ----------------------------------------------------------------------------------
    # websocket : HTTPWebSocket | dict, optional
    # --- Limit concurrent sockets and inbound message bytes for both endpoints.
    # --- CORS_ALLOW_ORIGINS adds browser origins to the same-origin policy.
    # --- Use exact HTTP(S) origins including the port when it is nonstandard.
    # ----------------------------------------------------------------------------------
    websocket: HTTPWebSocket | dict = field(
        default_factory=lambda: HTTPWebSocket(
            max_connections=Env.get("WEBSOCKET_MAX_CONNECTIONS", 128),
            max_message_size=Env.get("WEBSOCKET_MAX_MESSAGE_SIZE", 1024 * 1024),
            allow_origins=Env.get("CORS_ALLOW_ORIGINS", ()),
        ),
    )

    # ----------------------------------------------------------------------------------
    # proxies : HTTPProxies | dict, optional
    # --- Trusted reverse proxies allowed to supply forwarding headers.
    # ----------------------------------------------------------------------------------
    proxies: HTTPProxies | dict = field(
        default_factory=lambda: HTTPProxies(
            # --------------------------------------------------------------------------
            # trusted_proxies : list[str], optional
            # --- List of trusted proxy IP addresses or CIDR ranges.
            # --- Uses 'TRUSTED_PROXIES' env var or ['127.0.0.1'] if not set.
            # --------------------------------------------------------------------------
            trusted_proxies=Env.get("TRUSTED_PROXIES", ["127.0.0.1"]),
        ),
    )

    # ----------------------------------------------------------------------------------
    # security : HTTPSecurity | dict, optional
    # --- Allowed host names used to validate incoming requests.
    # ----------------------------------------------------------------------------------
    security: HTTPSecurity | dict = field(
        default_factory=lambda: HTTPSecurity(
            # --------------------------------------------------------------------------
            # allowed_hosts : list[str], optional
            # --- List of allowed host names for request validation.
            # --- Entries may use a leading wildcard for subdomains.
            # --- Orionis adds the non-local host from APP_URL to this list.
            # --- Host filtering is inactive when the resulting list is empty.
            # --------------------------------------------------------------------------
            allowed_hosts=Env.get("ALLOWED_HOSTS", []),
        ),
    )

    # ----------------------------------------------------------------------------------
    # rate_limit : HTTPRateLimit | dict, optional
    # --- Global request limits and the time window used to count requests.
    # ----------------------------------------------------------------------------------
    rate_limit: HTTPRateLimit | dict = field(
        default_factory=lambda: HTTPRateLimit(
            # --------------------------------------------------------------------------
            # rate_limit_enabled : bool, optional
            # --- Enable or disable global rate limiting.
            # --- Uses 'RATE_LIMIT_ENABLED' env var or False if not set.
            # --------------------------------------------------------------------------
            rate_limit_enabled=Env.get("RATE_LIMIT_ENABLED", False),
            # --------------------------------------------------------------------------
            # rate_limit_requests : int, optional
            # --- Maximum number of requests allowed per time window.
            # --- Uses 'RATE_LIMIT_REQUESTS' env var or 100 if not set.
            # --------------------------------------------------------------------------
            rate_limit_requests=Env.get("RATE_LIMIT_REQUESTS", 100),
            # --------------------------------------------------------------------------
            # rate_limit_window_seconds : int, optional
            # --- Time window in seconds for rate limit counting.
            # --- Uses 'RATE_LIMIT_WINDOW' env var or 60 if not set.
            # --------------------------------------------------------------------------
            rate_limit_window_seconds=Env.get("RATE_LIMIT_WINDOW", 60),
            # --------------------------------------------------------------------------
            # rate_limit_store : str, optional
            # --- Select memory for per-process quotas or redis for shared quotas.
            # --------------------------------------------------------------------------
            rate_limit_store=Env.get("RATE_LIMIT_STORE", "memory"),
            # --------------------------------------------------------------------------
            # rate_limit_max_keys : int, optional
            # --- Reject new clients instead of evicting active memory quotas.
            # --------------------------------------------------------------------------
            rate_limit_max_keys=Env.get("RATE_LIMIT_MAX_KEYS", 10_000),
            # --------------------------------------------------------------------------
            # rate_limit_max_events : int, optional
            # --- Reject new events instead of evicting active memory quotas.
            # --------------------------------------------------------------------------
            rate_limit_max_events=Env.get("RATE_LIMIT_MAX_EVENTS", 100_000),
            # --------------------------------------------------------------------------
            # rate_limit_redis : Redis | dict, optional
            # --- Redis connection settings for shared quotas; the connection is lazy.
            # --------------------------------------------------------------------------
            rate_limit_redis=Redis(
                endpoint=Env.get("REDIS_HOST", "127.0.0.1"),
                port=Env.get("REDIS_PORT", 6379),
                db=Env.get("REDIS_DB", 0),
                password=Env.get("REDIS_PASSWORD", None),
            ),
            # --------------------------------------------------------------------------
            # rate_limit_redis_prefix : str, optional
            # --- Namespace prefix used for Redis quota keys.
            # --------------------------------------------------------------------------
            rate_limit_redis_prefix=Env.get(
                "RATE_LIMIT_REDIS_PREFIX",
                "orionis:http:rate-limit",
            ),
            # --------------------------------------------------------------------------
            # rate_limit_redis_timeout_seconds : int, optional
            # --- Timeout in seconds for each complete Redis attempt.
            # --------------------------------------------------------------------------
            rate_limit_redis_timeout_seconds=Env.get("RATE_LIMIT_REDIS_TIMEOUT", 1),
        ),
    )
