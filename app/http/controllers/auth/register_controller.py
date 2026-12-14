from orionis.http import HttpResponse
from orionis.http.default.controllers.register_controller import (
    RegisterController as BaseRegisterController,
)
from orionis.http.request import Request
from orionis.mail.entities.result import MailResult
from orionis.orm import Model
from app.http.schemas.auth.register import RegisterSchema

class RegisterController(BaseRegisterController):

    async def index(
        self,
    ) -> HttpResponse:
        """
        Return the registration page response.

        Returns
        -------
        HttpResponse
            Rendered response for the registration page.
        """
        return await super().index()

    async def register(
        self,
        payload: RegisterSchema,
        request: Request,
    ) -> HttpResponse:
        """
        Handle the registration form submission.

        Parameters
        ----------
        payload : RegisterSchema
            Validated account data supplied by schema injection.

        request : Request
            Current request and its trusted execution context.

        Returns
        -------
        HttpResponse
            Redirect to login after the account is created.
        """
        return await super().register(payload, request)

    async def sendVerificationEmail(
        self,
        base_url: str,
        user: Model,
    ) -> MailResult:
        """
        Send a verification email to the newly registered user.

        Parameters
        ----------
        base_url : str
            Application URL used to construct the verification link.
        user : Model
            Registered identity that will receive the verification email.

        Returns
        -------
        MailResult
            The result of the email sending operation.
        """
        return await super().sendVerificationEmail(base_url, user)

    async def verifyEmail(
        self,
        request: Request,
    ) -> HttpResponse:
        """
        Activate the account addressed by a verification link.

        Parameters
        ----------
        request : Request
            Incoming request carrying the encrypted identifier in its query
            string.

        Returns
        -------
        HttpResponse
            Rendered outcome page reporting the verification state.
        """
        return await super().verifyEmail(request)
