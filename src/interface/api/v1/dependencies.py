"""
Dependencias de la API: construcción de repositorios, casos de uso y handlers.

Centraliza la creación de la cadena Repository → UseCase → Handler para cada
recurso, de modo que las rutas solo declaran qué handler necesitan vía Depends().
"""
from typing import Optional
from application.user.interface import CreateUserHandler, ListUsersHandler, UpdateUserHandler, SoftDeleteUserHandler
from application.user.use_cases import CreateUserUseCase, ListUsersUseCase, UpdateUserUseCase, SoftDeleteUserUseCase
from infrastructure.repositories.user.nosql_user_repository import NOSQLUserRepository
from infrastructure.database.mongodb_client import MongoDBClient

# Cliente de DB compartido (singleton)
_mongo_client: Optional[MongoDBClient] = None


def get_mongo_client() -> MongoDBClient:
    global _mongo_client
    if _mongo_client is None:
        _mongo_client = MongoDBClient()
    return _mongo_client


def get_create_user_handler() -> CreateUserHandler:
    """Handler para POST /user/create."""
    client = get_mongo_client()
    repo = NOSQLUserRepository(client)
    use_case = CreateUserUseCase(repo)
    return CreateUserHandler(use_case)


def get_list_users_handler() -> ListUsersHandler:
    """Handler para GET /user/list."""
    client = get_mongo_client()
    repo = NOSQLUserRepository(client)
    use_case = ListUsersUseCase(repo)
    return ListUsersHandler(use_case)


def get_update_user_handler() -> UpdateUserHandler:
    """Handler para PATCH /user/update."""
    client = get_mongo_client()
    repo = NOSQLUserRepository(client)
    use_case = UpdateUserUseCase(repo)
    return UpdateUserHandler(use_case)


def get_soft_delete_user_handler() -> SoftDeleteUserHandler:
    """Handler para DELETE /user/delete (soft delete)."""
    client = get_mongo_client()
    repo = NOSQLUserRepository(client)
    use_case = SoftDeleteUserUseCase(repo)
    return SoftDeleteUserHandler(use_case)