"""
Provide translatable validation messages for password resets.
"""

from orionis.http.default.schemas.reset_password import (
    ResetPasswordSchema as BaseResetPasswordSchema,
)
from orionis.schemas.constraints import (
    ConfirmPassword,
    MaxLength,
    MinLength,
    StrongPassword,
)
from orionis.schemas.fields import Field
from orionis.schemas.metadata import Message


class ResetPasswordSchema(BaseResetPasswordSchema):
    """
    Retain the framework's email and token checks for the reset form.

    Attributes
    ----------
    password : str
        New password subject to the same strength policy as registration.
    password_confirmation : str
        Repeated password that must match the proposed value.
    """

    password: Field[
        str,
        Message("Enter a new password."),
        MinLength(8, message="Password must be at least 8 characters long."),
        MaxLength(1024, message="Password must not exceed 1024 characters."),
        StrongPassword(
            message=(
                "Use at least 8 characters, an uppercase letter, "
                "a lowercase letter and a number."
            ),
        ),
    ]

    password_confirmation: Field[
        str,
        Message("Confirm your new password."),
        MinLength(1, message="Confirm your new password."),
        MaxLength(
            1024,
            message="Password confirmation must not exceed 1024 characters.",
        ),
        ConfirmPassword(message="Password confirmation does not match."),
    ]
