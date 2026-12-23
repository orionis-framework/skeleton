"""
Configure the generated OpenAPI document.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from orionis.environment import Env
from orionis.foundation.config.openapi import Contact, Info, License, OpenAPIConfig


@dataclass(frozen=True, kw_only=True)
class BootstrapOpenAPI(OpenAPIConfig):
    """
    Select the specification version and describe the API in the info object.
    """

    # ----------------------------------------------------------------------------------
    # spec_version : str, optional
    # --- OpenAPI specification used by /openapi.json. Supported values are '3.1.0'
    # --- and '3.2.1'. Defaults to OPENAPI_SPEC_VERSION or '3.2.1'.
    # ----------------------------------------------------------------------------------
    spec_version: str = field(
        default_factory=lambda: Env.get(
            "OPENAPI_SPEC_VERSION",
            OpenAPIConfig.DEFAULT_SPEC_VERSION,
        ),
    )

    # ----------------------------------------------------------------------------------
    # info : Info | dict, optional
    # --- Public API information displayed by Swagger UI. The title and version come
    # --- from config/app.py through app.name (APP_NAME) and app.version (APP_VERSION).
    # --- The contract omits unset terms, contact and license information.
    # ----------------------------------------------------------------------------------
    info: Info | dict[str, object] = field(
        default_factory=lambda: Info(
            # --------------------------------------------------------------------------
            # summary : str, optional
            # --- Use OPENAPI_SUMMARY or describe the starter API by default.
            # --------------------------------------------------------------------------
            summary=Env.get("OPENAPI_SUMMARY", "Orionis Slim API"),
            # --------------------------------------------------------------------------
            # description : str, optional
            # --- Use OPENAPI_DESCRIPTION or explain how to try the example endpoint.
            # --------------------------------------------------------------------------
            description=Env.get(
                "OPENAPI_DESCRIPTION",
                "Call `GET /api/example` to inspect the JSON response. "
                "This operation requires no authentication.",
            ),
            # --------------------------------------------------------------------------
            # terms_of_service : str, optional
            # --- Public HTTP(S) URL of the API terms of service.
            # --- Defaults to OPENAPI_TERMS_OF_SERVICE or None.
            # --------------------------------------------------------------------------
            terms_of_service=Env.get("OPENAPI_TERMS_OF_SERVICE", None),
            # --------------------------------------------------------------------------
            # contact : Contact, optional
            # --- Public support team, HTTP(S) website and email address.
            # --- OPENAPI_CONTACT_NAME, OPENAPI_CONTACT_URL and OPENAPI_CONTACT_EMAIL
            # --- each default to None. Leave all three unset to omit the contact.
            # --------------------------------------------------------------------------
            contact=Contact.optional(
                name=Env.get("OPENAPI_CONTACT_NAME", None),
                url=Env.get("OPENAPI_CONTACT_URL", None),
                email=Env.get("OPENAPI_CONTACT_EMAIL", None),
            ),
            # --------------------------------------------------------------------------
            # license : License, optional
            # --- OPENAPI_LICENSE_NAME is required when publishing a license.
            # --- Use OPENAPI_LICENSE_IDENTIFIER for an SPDX expression or
            # --- OPENAPI_LICENSE_URL for an HTTP(S) link. All three default to None.
            # --------------------------------------------------------------------------
            license=License.optional(
                name=Env.get("OPENAPI_LICENSE_NAME", None),
                identifier=Env.get("OPENAPI_LICENSE_IDENTIFIER", None),
                url=Env.get("OPENAPI_LICENSE_URL", None),
            ),
        ),
    )
