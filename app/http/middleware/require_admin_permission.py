from orionis.auth.middleware import RequirePermissionMiddleware

class RequireAdminPermission(RequirePermissionMiddleware):
    """Require the permission granted to the seeded administrator."""

    permissions = ("full_access",)
