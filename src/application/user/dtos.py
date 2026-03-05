from pydantic import BaseModel
from typing import Optional


class CreateUserDTO(BaseModel):
    name: str
    last_name: str
    email: str
    address:str
    zip_code:int
    actor_email: Optional[str] = None


class ListUsersDTO(BaseModel):
    """Query params para listar usuarios (paginación opcional)."""
    limit: Optional[int] = 100
    offset: Optional[int] = 0

    class Config:
        # Permite usar ListUsersDTO desde query params en GET
        extra = "ignore"


class UpdateUserDTO(BaseModel):
    """Identificación por email; solo se pueden actualizar last_name, address, zip_code (PATCH)."""
    email: str
    last_name: Optional[str] = None
    address: Optional[str] = None
    zip_code: Optional[int] = None
    actor_email: Optional[str] = None


class SoftDeleteUserDTO(BaseModel):
    """Identificación por email para borrado lógico."""
    email: str
    actor_email: Optional[str] = None
