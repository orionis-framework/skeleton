"""
Test registration, login and recovery schemas with an isolated uniqueness check.
"""

from secrets import token_hex, token_urlsafe
from unittest.mock import patch
from orionis.schemas.constraints import Unique
from orionis.schemas.exceptions.validation import ValidationException
from orionis.schemas.validator import Schema as Validator
from orionis.test import TestCase
from app.http.schemas.auth.forgot_password import ForgotPasswordSchema
from app.http.schemas.auth.login import LoginSchema
from app.http.schemas.auth.register import RegisterSchema
from app.http.schemas.auth.reset_password import ResetPasswordSchema


class TestAccountSchemas(TestCase):
    """
    Verify identity normalization and registration field limits.
    """

    async def testIdentityNormalization(self) -> None:
        """
        Validate one identity during registration, sign-in and password recovery.

        Returns
        -------
        None
            Check the trimmed name and matching emails for uniqueness and login.
        """
        secret = "Az7" + token_hex()
        data = {
            "name": "  Sample User  ",
            "email": "  Sample@Example.com  ",
            "password": secret,
            "password_confirmation": secret,
        }
        with patch.object(Unique, "enforce", return_value=True) as unique:
            account = await Validator.validate(data, RegisterSchema)

        self.assertEqual(account.name, "Sample User")
        self.assertEqual(account.email, "sample@example.com")
        self.assertEqual(unique.await_args.args[1], account.email)
        login = await Validator.validate(data, LoginSchema)
        self.assertEqual(login.email, account.email)
        recovery = await Validator.validate(data, ForgotPasswordSchema)
        self.assertEqual(recovery.email, account.email)

    async def testRegisterLimits(self) -> None:
        """
        Validate registration fields after trimming the supplied name.

        Returns
        -------
        None
            Verify field errors for blank, short and oversized values.
        """
        secret = "Az7" + token_hex()
        data = {
            "name": "Sample User",
            "email": "sample@example.com",
            "password": secret,
            "password_confirmation": secret,
        }
        with patch.object(Unique, "enforce", return_value=True):
            for field, value in (
                ("name", " " * 8),
                ("name", "  Abc  "),
                ("name", "a" * 256),
                ("email", "a" * 256 + "@example.com"),
                ("password", "a" * 1025),
            ):
                with self.assertRaises(  # noqa: PT027 - Orionis TestCase
                    ValidationException,
                ) as error:
                    await Validator.validate({**data, field: value}, RegisterSchema)
                self.assertIn(field, error.exception.errors)

    async def testResetValidation(self) -> None:
        """
        Check password reset messages and the inherited token constraints.

        Returns
        -------
        None
            Verify that the form can translate field errors and accept valid input.
        """
        secret = "Az7" + token_hex()
        data = {
            "email": "sample@example.com",
            "token": token_urlsafe(32),
            "password": secret,
            "password_confirmation": secret,
        }
        result = await Validator.validate(data, ResetPasswordSchema)
        self.assertEqual(result.email, data["email"])

        for field, value, message in (
            ("password", "a", "Password must be at least 8 characters long."),
            ("password", "a" * 1025, "Password must not exceed 1024 characters."),
            ("password_confirmation", "", "Confirm your new password."),
            (
                "password_confirmation",
                secret + "0",
                "Password confirmation does not match.",
            ),
            ("token", "invalid", None),
            ("email", "invalid", None),
        ):
            with self.assertRaises(  # noqa: PT027 - Orionis TestCase
                ValidationException,
            ) as error:
                await Validator.validate({**data, field: value}, ResetPasswordSchema)
            self.assertIn(field, error.exception.errors)
            if message:
                self.assertEqual(error.exception.errors[field][0]["message"], message)
