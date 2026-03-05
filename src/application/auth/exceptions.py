# src/application/auth/exceptions.py

class InvalidSamlAssertionError(Exception):
    """La assertion SAML no es válida o no contiene información necesaria."""
    pass

class UserNotFoundError(Exception):
    """No se encontró un usuario con el email proporcionado."""
    pass

class TokenGenerationError(Exception):
    """Error al generar tokens JWT / de sesión."""
    pass
