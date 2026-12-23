"""
Load application identity and runtime settings from the environment.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import cast
from orionis.environment import Env
from orionis.foundation.config.app import App, Cipher, Environments


@dataclass(frozen=True, kw_only=True)
class BootstrapApp(App):
    """
    Set the name, version, locale, time zone and encryption options.
    """

    # ----------------------------------------------------------------------------------
    # name : str, optional
    # --- Application name. Defaults to the value of the
    # --- 'APP_NAME' environment variable or 'Orionis Application'.
    # ----------------------------------------------------------------------------------
    name: str = field(
        default_factory=lambda: cast("str", Env.get("APP_NAME", "Orionis Application")),
    )

    # ----------------------------------------------------------------------------------
    # version : str, optional
    # --- Application release version. Defaults to the value of the
    # --- 'APP_VERSION' environment variable or '1.0.0'.
    # ----------------------------------------------------------------------------------
    version: str = field(
        default_factory=lambda: cast(
            "str", Env.get("APP_VERSION", App.DEFAULT_VERSION)
        ),
    )

    # ----------------------------------------------------------------------------------
    # env : str | Environments, optional
    # --- The environment in which the application runs. Defaults to the value of the
    # --- 'APP_ENV' environment variable or Environments.DEVELOPMENT.
    # ----------------------------------------------------------------------------------
    env: str | Environments = field(
        default_factory=lambda: cast(
            "str | Environments", Env.get("APP_ENV", Environments.DEVELOPMENT)
        ),
    )

    # ----------------------------------------------------------------------------------
    # debug : bool, optional
    # --- Whether debug mode is enabled. Defaults to the value of the 'APP_DEBUG'
    # --- environment variable or True.
    # ----------------------------------------------------------------------------------
    debug: bool = field(
        default_factory=lambda: cast("bool", Env.get("APP_DEBUG", True)),
    )

    # ----------------------------------------------------------------------------------
    # timezone : str, optional
    # --- The timezone of the application. Defaults to the value of the 'APP_TIMEZONE'
    # --- environment variable or 'UTC'.
    # ----------------------------------------------------------------------------------
    timezone: str = field(
        default_factory=lambda: cast("str", Env.get("APP_TIMEZONE", "UTC")),
    )

    # ----------------------------------------------------------------------------------
    # locale : str, optional
    # --- The locale for the application. Defaults to the value of the 'APP_LOCALE'
    # --- environment variable or 'en'.
    # ----------------------------------------------------------------------------------
    locale: str = field(
        default_factory=lambda: cast("str", Env.get("APP_LOCALE", "en")),
    )

    # ----------------------------------------------------------------------------------
    # fallback_locale : str, optional
    # --- The locale used when a translation is missing. Defaults to the value of the
    # --- 'APP_FALLBACK_LOCALE' environment variable or 'en'.
    # ----------------------------------------------------------------------------------
    fallback_locale: str = field(
        default_factory=lambda: cast("str", Env.get("APP_FALLBACK_LOCALE", "en")),
    )

    # ----------------------------------------------------------------------------------
    # language_path : str, optional
    # --- Relative path to the JSON translation files. Defaults to the value of the
    # --- 'APP_LANGUAGE_PATH' environment variable or 'resources/lang/'.
    # ----------------------------------------------------------------------------------
    language_path: str = field(
        default_factory=lambda: cast(
            "str", Env.get("APP_LANGUAGE_PATH", "resources/lang/")
        ),
    )

    # ----------------------------------------------------------------------------------
    # cipher : str | Cipher, optional
    # --- The cipher used for encryption. Defaults to the value of the 'APP_CIPHER'
    # --- environment variable or Cipher.AES_256_GCM.
    # ----------------------------------------------------------------------------------
    cipher: str | Cipher = field(
        default_factory=lambda: cast(
            "str | Cipher", Env.get("APP_CIPHER", Cipher.AES_256_GCM)
        ),
    )

    # ----------------------------------------------------------------------------------
    # key : str | bytes | None, optional
    # --- The encryption key for the application. Defaults to the value of the
    # --- 'APP_KEY' environment variable or None.
    # ----------------------------------------------------------------------------------
    key: str | bytes | None = field(
        default_factory=lambda: cast("str | bytes | None", Env.get("APP_KEY", None)),
    )

    # ----------------------------------------------------------------------------------
    # maintenance : bool, optional
    # --- Indicates whether the application is in maintenance mode. Defaults to the
    # --- value of the 'APP_MAINTENANCE' environment variable or False.
    # ----------------------------------------------------------------------------------
    maintenance: bool = field(
        default_factory=lambda: cast("bool", Env.get("APP_MAINTENANCE", False)),
    )
