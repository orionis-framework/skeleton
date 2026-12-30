"""
Test the access policies of compiled Inertia account routes.
"""

from orionis.auth.middleware import (
    AuthenticateSessionMiddleware,
    GuestMiddleware,
    ResolveSessionIdentityMiddleware,
)
from orionis.http.routes.entities.compiled_route import CompiledPageRoute
from orionis.http.routes.loader import RouteLoader
from orionis.test import TestCase
from app.http.middleware.require_admin_permission import RequireAdminPermission


class TestPageRoutes(TestCase):
    """
    Inspect controller bindings, middleware and form redirects in the route table.
    """

    def testSessionPolicies(self, loader: RouteLoader) -> None:
        """
        Load the compiled account routes and inspect their access policies.

        Parameters
        ----------
        loader : RouteLoader
            Route loader used by the HTTP kernel for this application.

        Returns
        -------
        None
            Check action bindings, access middleware and form redirect targets.
        """
        routes = loader.load()
        policies = {
            ResolveSessionIdentityMiddleware: ("/", "/verify-email"),
            GuestMiddleware: (
                "/login",
                "/sign-up",
                "/forgot-password",
                "/reset-password",
            ),
            AuthenticateSessionMiddleware: (
                "/home",
                "/profile",
                "/admin/roles",
                "/admin/users",
            ),
        }
        for guard, paths in policies.items():
            for path in paths:
                with self.subTest(path=path):
                    route = routes["GET"]["static"][path]
                    self.assertIsInstance(route, CompiledPageRoute)
                    self.assertTrue(route.action.get("class"))
                    self.assertTrue(route.action.get("method"))
                    self.assertIn(guard, route.compiled_middlewares)
                    if path.startswith("/admin/"):
                        self.assertIn(
                            RequireAdminPermission, route.compiled_middlewares
                        )

        posts = routes["POST"]["static"]
        for path in policies[GuestMiddleware]:
            with self.subTest(form=path):
                self.assertIn(GuestMiddleware, posts[path].compiled_middlewares)
                self.assertEqual(posts[path].page_form[0], path)
        for path in ("/profile/password", "/logout"):
            self.assertIn(
                AuthenticateSessionMiddleware, posts[path].compiled_middlewares
            )
        self.assertEqual(posts["/profile/password"].page_form[0], "/profile")
