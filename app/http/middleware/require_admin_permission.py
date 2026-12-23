"""
Protect administrative routes with the application permission check.
"""

from orionis.auth.middleware import RequirePermissionMiddleware


class RequireAdminPermission(RequirePermissionMiddleware):
    """
    Require the authenticated account to have the full_access permission.
    """

    permissions = ("full_access",)
