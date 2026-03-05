"""
Casos de uso del agregado User.
Cada clase orquesta entidades, value objects y repositorio.
"""
from datetime import datetime, timezone

from domain.user.entity import User
from domain.shared.email import Email
from domain.user.user_repository import UserRepository


class CreateUserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, dto):
        # Domain validation handled by Entities + Value Objects
        email_vo = Email(dto.email)
        now = datetime.now(timezone.utc)
        actor = dto.actor_email
        user = User(
            user_id=None,
            name=dto.name,
            email=email_vo,
            last_name=dto.last_name,
            address=dto.address,
            zip_code=dto.zip_code,
            created_by=actor,
            created_at=now,
            updated_by=actor,
            updated_at=now,
        )
        return self.repository.create(user)


class ListUsersUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, dto):
        filters = {
            "limit": dto.limit,
            "offset": dto.offset,
        }
        return self.repository.get_user_list(filters)

class UpdateUserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, dto):
        user = self.repository.find_by_email(dto.email)
        if not user:
            raise ValueError("User not found")
        last_name = dto.last_name if dto.last_name is not None else user.last_name
        address = dto.address if dto.address is not None else user.address
        zip_code = dto.zip_code if dto.zip_code is not None else user.zip_code
        if (last_name, address, zip_code) == (user.last_name, user.address, user.zip_code):
            return "Nothing to update"
        now = datetime.now(timezone.utc)
        actor = dto.actor_email or user.updated_by
        updated = User(
            user_id=user.user_id,
            name=user.name,
            email=user.email,
            last_name=last_name,
            address=address,
            zip_code=zip_code,
            created_by=user.created_by,
            created_at=user.created_at,
            updated_by=actor,
            updated_at=now,
        )
        return self.repository.update(updated)


class SoftDeleteUserUseCase:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, dto):
        result = self.repository.soft_delete(dto.email)
        if result is None:
            raise ValueError("User not found")
        return result