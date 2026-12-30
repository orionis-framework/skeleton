"""
Register Inertia page controllers, form redirects and access policies.
"""

from orionis.auth.middleware import AuthenticateSessionMiddleware, GuestMiddleware, ResolveSessionIdentityMiddleware
from orionis.support.facades import Route
from app.http.controllers.admin.administration_controller import AdministrationController
from app.http.controllers.auth.forgot_password_controller import ForgotPasswordController
from app.http.controllers.auth.login_controller import LoginController
from app.http.controllers.auth.register_controller import RegisterController
from app.http.controllers.home_controller import HomeController
from app.http.controllers.profile.profile_controller import ProfileController
from app.http.middleware.require_admin_permission import RequireAdminPermission

Route.get("/", [HomeController, "welcome"]).middleware(ResolveSessionIdentityMiddleware).name("welcome")
Route.get("/verify-email", [RegisterController, "verifyEmail"]).middleware(ResolveSessionIdentityMiddleware).name("verify-email")

Route.group(middleware=GuestMiddleware, routes=[
    Route.get("/login", [LoginController, "index"]),
    Route.post("/login", [LoginController, "login"]).pageForm(back="/login").name("login"),
    Route.get("/sign-up", [RegisterController, "index"]),
    Route.post("/sign-up", [RegisterController, "register"]).pageForm(back="/sign-up").name("register"),
    Route.get("/forgot-password", [ForgotPasswordController, "index"]),
    Route.post("/forgot-password", [ForgotPasswordController, "sendResetLinkEmail"]).pageForm(back="/forgot-password").name("forgot-password"),
    Route.get("/reset-password", [ForgotPasswordController, "showResetForm"]).name("password.reset"),
    Route.post("/reset-password", [ForgotPasswordController, "resetPassword"]).pageForm(back="/reset-password").name("password.update"),
])

Route.group(middleware=AuthenticateSessionMiddleware, routes=[
    Route.get("/home", [HomeController, "home"]).name("home"),
    Route.post("/logout", [LoginController, "logout"]).name("logout"),
    Route.get("/profile", [ProfileController, "index"]).name("profile"),
    Route.post("/profile/password", [ProfileController, "changePassword"]).pageForm(back="/profile").name("profile.password"),
    Route.group(prefix="/admin", middleware=RequireAdminPermission, routes=[
        Route.get("/roles", [AdministrationController, "roles"]).name("admin.roles"),
        Route.get("/users", [AdministrationController, "users"]).name("admin.users"),
    ]),
])
