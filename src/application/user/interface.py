"""
Handlers de usuario: exponen cada caso de uso con un método handle(dto).
La capa HTTP (rutas) solo conoce estos handlers y los DTOs.
"""
from application.user.use_cases import CreateUserUseCase, ListUsersUseCase, UpdateUserUseCase, SoftDeleteUserUseCase
from application.user.dtos import CreateUserDTO, ListUsersDTO, UpdateUserDTO, SoftDeleteUserDTO


class CreateUserHandler:
    def __init__(self, use_case: CreateUserUseCase):
        self.use_case = use_case

    def handle(self, dto: CreateUserDTO, actor_email: str | None = None):
        dto.actor_email = actor_email
        return self.use_case.execute(dto)


class ListUsersHandler:
    def __init__(self, use_case: ListUsersUseCase):
        self.use_case = use_case

    def handle(self, dto: ListUsersDTO):
        return self.use_case.execute(dto)

class UpdateUserHandler:
    def __init__(self, use_case: UpdateUserUseCase):
        self.use_case = use_case

    def handle(self, dto: UpdateUserDTO, actor_email: str | None = None):
        dto.actor_email = actor_email
        return self.use_case.execute(dto)


class SoftDeleteUserHandler:
    def __init__(self, use_case: SoftDeleteUserUseCase):
        self.use_case = use_case

    def handle(self, dto: SoftDeleteUserDTO, actor_email: str | None = None):
        dto.actor_email = actor_email
        return self.use_case.execute(dto)

