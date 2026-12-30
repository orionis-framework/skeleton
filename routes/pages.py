"""
Register Inertia page controllers, form redirects and access policies.
"""

from orionis.auth.middleware import (
    AuthenticateSessionMiddleware,
    GuestMiddleware,
    ResolveSessionIdentityMiddleware,
)
from orionis.support.facades import Route
from app.http.controllers.admin.administration_controller import (
    AdministrationController,
)
from app.http.controllers.auth.forgot_password_controller import (
    ForgotPasswordController,
)
from app.http.controllers.auth.login_controller import LoginController
from app.http.controllers.auth.register_controller import RegisterController
from app.http.controllers.home_controller import HomeController
from app.http.controllers.profile.profile_controller import ProfileController
from app.http.middleware.require_admin_permission import RequireAdminPermission

_LOGIN = "/login"
_SIGN_UP = "/sign-up"
_FORGOT = "/forgot-password"
_RESET = "/reset-password"

Route.get("/", [HomeController, "welcome"]).middleware(
    ResolveSessionIdentityMiddleware
).name("welcome")
Route.get("/verify-email", [RegisterController, "verifyEmail"]).middleware(
    ResolveSessionIdentityMiddleware,
).name("verify-email")

Route.group(
    middleware=GuestMiddleware,
    routes=[
        Route.get(_LOGIN, [LoginController, "index"]),
        Route.post(_LOGIN, [LoginController, "login"])
        .pageForm(back=_LOGIN)
        .name("login"),
        Route.get(_SIGN_UP, [RegisterController, "index"]),
        Route.post(_SIGN_UP, [RegisterController, "register"])
        .pageForm(back=_SIGN_UP)
        .name("register"),
        Route.get(_FORGOT, [ForgotPasswordController, "index"]),
        Route.post(_FORGOT, [ForgotPasswordController, "sendResetLinkEmail"])
        .pageForm(back=_FORGOT)
        .name("forgot-password"),
        Route.get(_RESET, [ForgotPasswordController, "showResetForm"]).name(
            "password.reset"
        ),
        Route.post(_RESET, [ForgotPasswordController, "resetPassword"])
        .pageForm(back=_RESET)
        .name("password.update"),
    ],
)

Route.group(
    middleware=AuthenticateSessionMiddleware,
    routes=[
        Route.get("/home", [HomeController, "home"]).name("home"),
        Route.post("/logout", [LoginController, "logout"]).name("logout"),
        Route.get("/profile", [ProfileController, "index"]).name("profile"),
        Route.post("/profile/password", [ProfileController, "changePassword"])
        .pageForm(
            back="/profile",
        )
        .name("profile.password"),
        Route.group(
            prefix="/admin",
            middleware=RequireAdminPermission,
            routes=[
                Route.get("/roles", [AdministrationController, "roles"]).name(
                    "admin.roles"
                ),
                Route.get("/users", [AdministrationController, "users"]).name(
                    "admin.users"
                ),
            ],
        ),
    ],
)
