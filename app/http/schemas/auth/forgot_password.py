"""
Define the input accepted by the password recovery form.
"""

from orionis.schemas import Schema
from orionis.schemas.constraints import Email, MaxLength
from orionis.schemas.fields import Field
from orionis.schemas.metadata import Message


class ForgotPasswordSchema(Schema):
    """
    Validate the account address supplied for password recovery.

    Attributes
    ----------
    email : str
        Recipient address limited to 255 characters.
    """

    email: Field[
        str,
        Message("Enter a valid email address."),
        MaxLength(255, message="Enter a valid email address."),
        Email(message="Enter a valid email address."),
    ]

    def __post_init__(self) -> None:
        """
        Normalize the recovery address before validating it.

        Returns
        -------
        None
            Use the same trimmed, lowercase email as registration and login.
        """
        self.email = self.email.strip().lower()
