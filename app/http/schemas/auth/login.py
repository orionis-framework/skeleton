"""
Define the fields accepted by the browser login form.
"""

from orionis.schemas import Schema
from orionis.schemas.constraints import Email, MaxLength, MinLength
from orionis.schemas.fields import Field, Nullable
from orionis.schemas.metadata import Message


class LoginSchema(Schema):
    """
    Validate sign-in credentials and the optional remember setting.

    Attributes
    ----------
    email : str
        Email address used to look up the account.
    password : str
        Submitted password checked by the session guard.
    remember : str or None
        Checkbox value requesting a persistent login.
    """

    email: Field[
        str,
        Message("Email must be a string."),
        MinLength(5, message="Email must be at least 5 characters long."),
        MaxLength(255, message="Email must not exceed 255 characters."),
        Email(message="Email must be a valid email address."),
    ]

    password: Field[
        str,
        Message("Password must be a string."),
        MinLength(8, message="Password must be at least 8 characters long."),
        MaxLength(4096, message="Password must not exceed 4096 characters."),
    ]

    remember: Nullable[str] = None

    def __post_init__(self) -> None:
        """
        Normalize the email address before account lookup.

        Returns
        -------
        None
            Store the trimmed, lowercase address on this schema.
        """
        self.email = self.email.strip().lower()
