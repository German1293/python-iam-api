# token_service.py
import os
from datetime import datetime, timedelta, timezone
from typing import Dict

import jwt  # PyJWT (asegúrate de instalar: pip install PyJWT)
from jwt import PyJWTError

# Valores de configuración: podrían venir desde tu módulo config
SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change_me_please")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRATION_TIME", "15"))
REFRESH_TOKEN_EXPIRE_DAYS = int(os.getenv("JWT_REFRESH_TOKEN_TIME", "7"))

class TokenService:
    def __init__(self, *, secret_key: str = SECRET_KEY, algorithm: str = ALGORITHM):
        self.secret_key = secret_key
        self.algorithm = algorithm

    def create_access_token(self, data: Dict) -> Dict:
        """
        Genera un access token JWT.
        :param data: dict conteniendo los claims / payload base (ej: {"email": ..., "user_id": ...})
        :return: dict con token y su expiración
        """
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire, "type": "access"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return {
            "access_token": encoded_jwt,
            "expiration": expire.isoformat()
        }

    def create_refresh_token(self, data: Dict) -> Dict:
        """
        Genera un refresh token JWT.
        """
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode.update({"exp": expire, "type": "refresh"})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return {
            "refresh_token": encoded_jwt,
            "expiration": expire.isoformat()
        }

    def decode_token(self, token: str) -> Dict:
        """
        Decodifica un token, verifica firma y expiración.
        Lanza excepción si inválido.
        """
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except PyJWTError as e:
            raise ValueError("Token inválido o expirado") from e

    def create_tokens_for_user(self, user_payload: Dict) -> Dict:
        """
        Conveniencia: genera ambos tokens (access + refresh) en un mismo llamado.
        """
        access = self.create_access_token(user_payload)
        refresh = self.create_refresh_token(user_payload)
        return {
            "access_token": access["access_token"],
            "access_token_expires": access["expiration"],
            "refresh_token": refresh["refresh_token"],
            "refresh_token_expires": refresh["expiration"],
        }
