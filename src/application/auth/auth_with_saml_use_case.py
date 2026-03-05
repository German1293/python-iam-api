# src/application/auth/saml_login_use_case.py

from typing import Dict, Any

from domain.auth.auth_gateway import AuthGateway
from domain.user.user_repository import UserRepository
from domain.shared.email import Email
from application.auth.token_service import TokenService

from application.auth.exceptions import (
    InvalidSamlAssertionError,
    UserNotFoundError,
    TokenGenerationError
)

class AuthWithSamlUseCase:
    def __init__(
        self,
        auth_gateway: AuthGateway,
        user_repo: UserRepository,
        token_service: TokenService,
    ):
        self.auth_gateway = auth_gateway
        self.user_repo = user_repo
        self.token_service = token_service

    def execute(self, request_dict: Dict[str, Any]) -> Dict[str, Any]:
        # 1. Validar assertion SAML
        user_data = self.auth_gateway.validate_assertion(request_dict)
        if not user_data or 'email' not in user_data:
            raise InvalidSamlAssertionError("Invalid SAML assertion: no email provided")

        # 2. Validar existencia del usuario
        email_vo = Email(user_data['email'])
        user = self.user_repo.find_by_email(email_vo)
        if not user:
            raise UserNotFoundError(f"User with email {email_vo} not found")

        # 3. Generar tokens
        try:
            payload = {
                "user_id": str(user.id),
                "email": user.email,
                "username": getattr(user, "username", None)
            }
            tokens = self.token_service.create_tokens_for_user(payload)
        except Exception as e:
            # puedes loguearlo si quieres
            raise TokenGenerationError("Could not generate authentication tokens") from e

        # 4. Retornar resultado
        return {
            "access_token": tokens["access_token"],
            "access_token_expires": tokens.get("access_token_expires"),
            "refresh_token": tokens["refresh_token"],
            "refresh_token_expires": tokens.get("refresh_token_expires"),
            "user": {
                "id": str(user.id),
                "email": user.email,
                "username": getattr(user, "username", None),
            }
        }
