# src/domain/auth/auth_gateway.py

from typing import Protocol, Optional, Dict

class AuthGateway(Protocol):
    """Interfaz para autenticación externa (SAML, OAuth, etc)."""

    def validate_assertion(self, request_dict: Dict) -> Optional[Dict]:
        """Valida la assertion / response del IdP, retorna datos del usuario o None."""
        ...

    def get_logout_url(self, request_dict: Dict) -> Optional[str]:
        """Retorna URL de logout si aplica, o None."""
        ...
