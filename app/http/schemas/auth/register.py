"""
Define registration fields and account uniqueness checks.
"""

from orionis.schemas import Schema
from orionis.schemas.constraints import (
    ConfirmPassword,
    Email,
    MaxLength,
    Pattern,
    StrongPassword,
    Unique,
)
from orionis.schemas.fields import Field
from orionis.schemas.metadata import Message


class RegisterSchema(Schema):
    """
    Validate the display name, email address and matching passwords.

    Attributes
    ----------
    name : str
        Display name with 6 to 255 characters after trimming.
    email : str
        Email address that must be unique in the users table.
    password : str
        Proposed password subject to the account strength policy.
    password_confirmation : str
        Repeated password that must match the proposed value.
    """

    name: Field[
        str,
        Message("Name must be a string."),
        MaxLength(255, message="Name must not exceed 255 characters."),
        # Count the first and last non-space characters toward the minimum.
        Pattern(
            r"\S.{4,253}\S",
            message="Name must be at least 6 characters long.",
        ),
    ]

    email: Field[
        str,
        Message("Email must be a string."),
        MaxLength(255, message="Email must not exceed 255 characters."),
        Email(message="Email must be a valid email address."),
        Unique(
            table="users",
            column="email",
            message="Email already exists. Please use a different email address.",
        ),
    ]

    password: Field[
        str,
        Message("Password must be a string."),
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
        Message("Password confirmation must be a string."),
        MaxLength(
            1024,
            message="Password confirmation must not exceed 1024 characters.",
        ),
        ConfirmPassword(message="Password confirmation does not match the password."),
    ]

    def __post_init__(self) -> None:
        """
        Normalize the name and email before the uniqueness check.

        Returns
        -------
        None
            Trim both fields and store the email address in lowercase.
        """
        self.name = self.name.strip()
        self.email = self.email.strip().lower()
