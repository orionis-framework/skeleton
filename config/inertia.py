"""
Configure Inertia pages for the application.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from orionis.environment import Env
from orionis.foundation.config.inertia import InertiaConfig


@dataclass(frozen=True, kw_only=True)
class BootstrapInertia(InertiaConfig):
    """
    Connect the browser entry, root template, shared props and SSR renderer.
    """

    # ----------------------------------------------------------------------------------
    # entry : str, optional
    # --- Vite entry key in the client manifest.
    # --- Defaults to INERTIA_ENTRY or "resources/js/app.tsx".
    # ----------------------------------------------------------------------------------
    entry: str = field(
        default_factory=lambda: Env.get("INERTIA_ENTRY", "resources/js/app.tsx"),
    )

    # ----------------------------------------------------------------------------------
    # client_path : str, optional
    # --- Directory containing package.json relative to the application root.
    # --- Defaults to INERTIA_CLIENT_PATH or ".".
    # ----------------------------------------------------------------------------------
    client_path: str = field(
        default_factory=lambda: Env.get("INERTIA_CLIENT_PATH", "."),
    )

    # ----------------------------------------------------------------------------------
    # auto_build : bool, optional
    # --- Allow serve to build trusted, npm-locked Orionis plugin clients in debug.
    # --- Defaults to INERTIA_AUTO_BUILD or True.
    # ----------------------------------------------------------------------------------
    auto_build: bool = field(
        default_factory=lambda: Env.get("INERTIA_AUTO_BUILD", True),
    )

    # ----------------------------------------------------------------------------------
    # manifest : str, optional
    # --- Keep the client manifest private when Vite builds on the public disk.
    # --- Defaults to INERTIA_MANIFEST or "storage/inertia/client/manifest.json".
    # ----------------------------------------------------------------------------------
    manifest: str = field(
        default_factory=lambda: Env.get(
            "INERTIA_MANIFEST",
            "storage/inertia/client/manifest.json",
        ),
    )

    # ----------------------------------------------------------------------------------
    # dev_origin : str | None, optional
    # --- Local Vite origin with an explicit port. Leave unset in production.
    # --- Defaults to INERTIA_DEV_ORIGIN or None.
    # ----------------------------------------------------------------------------------
    dev_origin: str | None = field(
        default_factory=lambda: Env.get("INERTIA_DEV_ORIGIN", None),
    )

    # ----------------------------------------------------------------------------------
    # root_id : str, optional
    # --- DOM mount ID shared by the browser and the server renderer.
    # --- Defaults to INERTIA_ROOT_ID or "app".
    # ----------------------------------------------------------------------------------
    root_id: str = field(
        default_factory=lambda: Env.get("INERTIA_ROOT_ID", "app"),
    )

    # ----------------------------------------------------------------------------------
    # root_view : str | None, optional
    # --- Select the HTML document under resources/views for initial page loads.
    # --- Defaults to INERTIA_ROOT_VIEW or "app".
    # ----------------------------------------------------------------------------------
    root_view: str | None = field(
        default_factory=lambda: Env.get("INERTIA_ROOT_VIEW", "app"),
    )

    # ----------------------------------------------------------------------------------
    # version : str | None, optional
    # --- Asset version sent with visits. Leave unset to derive it from the build.
    # --- Defaults to INERTIA_VERSION or None.
    # ----------------------------------------------------------------------------------
    version: str | None = field(
        default_factory=lambda: Env.get("INERTIA_VERSION", None),
    )

    # ----------------------------------------------------------------------------------
    # shared : str | None, optional
    # --- Dotted path to a class that provides shared props through props(request).
    # --- Defaults to INERTIA_SHARED or the account page props provider.
    # ----------------------------------------------------------------------------------
    shared: str | None = field(
        default_factory=lambda: Env.get(
            "INERTIA_SHARED",
            "app.http.shared.AccountProps",
        ),
    )

    # ----------------------------------------------------------------------------------
    # translations : bool, optional
    # --- Share the public translation groups with Inertia pages.
    # --- Defaults to INERTIA_TRANSLATIONS or True.
    # ----------------------------------------------------------------------------------
    translations: bool = field(
        default_factory=lambda: Env.get("INERTIA_TRANSLATIONS", True),
    )

    # ----------------------------------------------------------------------------------
    # translation_groups : tuple[str, ...] | list[str], optional
    # --- Expose only the named catalogs under resources/lang/<locale>/.
    # --- Defaults to INERTIA_TRANSLATION_GROUPS or ("ui",).
    # ----------------------------------------------------------------------------------
    translation_groups: tuple[str, ...] | list[str] = field(
        default_factory=lambda: Env.get("INERTIA_TRANSLATION_GROUPS", ("ui",)),
    )

    # ----------------------------------------------------------------------------------
    # encrypt_history : bool, optional
    # --- Request encryption of browser history entries on supported clients.
    # --- Defaults to INERTIA_ENCRYPT_HISTORY or True.
    # ----------------------------------------------------------------------------------
    encrypt_history: bool = field(
        default_factory=lambda: Env.get("INERTIA_ENCRYPT_HISTORY", True),
    )

    # ----------------------------------------------------------------------------------
    # preserve_big_integers : bool, optional
    # --- Use BigInt markers for integers outside the JavaScript safe range.
    # --- Defaults to INERTIA_PRESERVE_BIG_INTEGERS or False.
    # ----------------------------------------------------------------------------------
    preserve_big_integers: bool = field(
        default_factory=lambda: Env.get("INERTIA_PRESERVE_BIG_INTEGERS", False),
    )

    # ----------------------------------------------------------------------------------
    # external_origins : tuple[str, ...] | list[str], optional
    # --- Exact HTTPS origins allowed for external visits, without paths or wildcards.
    # --- Defaults to INERTIA_EXTERNAL_ORIGINS or ().
    # ----------------------------------------------------------------------------------
    external_origins: tuple[str, ...] | list[str] = field(
        default_factory=lambda: Env.get("INERTIA_EXTERNAL_ORIGINS", ()),
    )

    # ----------------------------------------------------------------------------------
    # ssr_url : str | None, optional
    # --- Private renderer origin. Also allow it in the HTTP client configuration.
    # --- Defaults to INERTIA_SSR_URL or None.
    # ----------------------------------------------------------------------------------
    ssr_url: str | None = field(
        default_factory=lambda: Env.get("INERTIA_SSR_URL", None),
    )

    # ----------------------------------------------------------------------------------
    # ssr_required : bool, optional
    # --- Return 503 if rendering fails. Requires a configured private renderer.
    # --- Defaults to INERTIA_SSR_REQUIRED or False.
    # ----------------------------------------------------------------------------------
    ssr_required: bool = field(
        default_factory=lambda: Env.get("INERTIA_SSR_REQUIRED", False),
    )

    # ----------------------------------------------------------------------------------
    # live : bool, optional
    # --- Include listener metadata for live page properties.
    # --- Defaults to INERTIA_LIVE or False.
    # ----------------------------------------------------------------------------------
    live: bool = field(
        default_factory=lambda: Env.get("INERTIA_LIVE", False),
    )

    # ----------------------------------------------------------------------------------
    # devtools : bool, optional
    # --- Enable session-local diagnostics only in local debug mode.
    # --- Defaults to INERTIA_DEVTOOLS or False.
    # ----------------------------------------------------------------------------------
    devtools: bool = field(
        default_factory=lambda: Env.get("INERTIA_DEVTOOLS", False),
    )

    # ----------------------------------------------------------------------------------
    # max_page_bytes : int, optional
    # --- Maximum size in bytes of the authorized JSON page. Must be positive.
    # --- Defaults to INERTIA_MAX_PAGE_BYTES or 1_048_576.
    # ----------------------------------------------------------------------------------
    max_page_bytes: int = field(
        default_factory=lambda: Env.get("INERTIA_MAX_PAGE_BYTES", 1_048_576),
    )

    # ----------------------------------------------------------------------------------
    # transfer_ttl : int, optional
    # --- Lifetime in seconds of a one-use redirect transfer. Must be positive.
    # --- Defaults to INERTIA_TRANSFER_TTL or 120.
    # ----------------------------------------------------------------------------------
    transfer_ttl: int = field(
        default_factory=lambda: Env.get("INERTIA_TRANSFER_TTL", 120),
    )
