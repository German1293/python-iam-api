"""
Rutas API v1: flujo por endpoint.

  Request (body/query/headers) → DTO → Handler.handle(dto) → UseCase.execute(dto) → Repo
       → orchestrate() mapea resultado y excepciones → Response (HTTP)

  Para auditoría, todos los endpoints aceptan el header:
    X-User-Email → inyectado como parámetro opcional audit_email.

  Archivos por capa:
    - application/user/dtos.py      → DTOs de entrada (CreateUserDTO, ListUsersDTO, …).
    - application/user/use_cases.py → Casos de uso (CreateUserUseCase, ListUsersUseCase, …).
    - application/user/interface.py → Handlers que exponen .handle(dto) por caso de uso.
    - interface/api/v1/dependencies.py → get_xxx_handler() = Repo → UseCase → Handler.
    - interface/api/v1/orchestrator.py  → orchestrate(handle_fn, *args, response_builder=…).

  Añadir endpoint:
    1. application/user: nuevo DTO, UseCase en use_cases.py, Handler en interface.py.
    2. dependencies.py: get_xxx_handler() que instancie Repo → UseCase → Handler.
    3. Aquí: ruta + Depends(get_xxx_handler) + orchestrate(handler.handle, dto, response_builder=…).
"""
from fastapi import APIRouter, Depends, Query, Header
from application.user.dtos import CreateUserDTO, ListUsersDTO, UpdateUserDTO, SoftDeleteUserDTO
from application.user.interface import CreateUserHandler, ListUsersHandler, UpdateUserHandler, SoftDeleteUserHandler
from interface.schemas.user_schema import UserResponse, UserListResponse, UserListItem
from interface.api.v1.orchestrator import orchestrate
from interface.api.v1.dependencies import (
    get_create_user_handler,
    get_list_users_handler,
    get_update_user_handler,
    get_soft_delete_user_handler,
)

router = APIRouter()

@router.post("/user/create", response_model=UserResponse)
async def create_user(
    dto: CreateUserDTO,
    handler: CreateUserHandler = Depends(get_create_user_handler),
    audit_email: str | None = Header(default=None, alias="X-User-Email"),
):
    """Canaliza el body al caso de uso CreateUser y devuelve UserResponse."""
    return orchestrate(
        handler.handle,
        dto,
        audit_email,
        response_builder=lambda msg: UserResponse(message=msg),
    )


@router.patch("/user/update", response_model=UserResponse)
async def update_user(
    dto: UpdateUserDTO,
    handler: UpdateUserHandler = Depends(get_update_user_handler),
    audit_email: str | None = Header(default=None, alias="X-User-Email"),
):
    return orchestrate(
        handler.handle,
        dto,
        audit_email,
        response_builder=lambda msg:UserResponse(message=msg)
    )

@router.get("/user/list", response_model=UserListResponse)
async def get_list_user(
    limit: int = Query(100, ge=1, le=1000, description="Máximo de usuarios a devolver"),
    offset: int = Query(0, ge=0, description="Registros a saltar"),
    handler: ListUsersHandler = Depends(get_list_users_handler)
):
    """Canaliza query params al caso de uso ListUsers y devuelve UserListResponse."""
    dto = ListUsersDTO(limit=limit, offset=offset)
    return orchestrate(
        handler.handle,
        dto,
        response_builder=lambda items: UserListResponse(
            users=[UserListItem(**u) for u in items]
        ),
    )

@router.delete("/user/delete", response_model=UserResponse)
async def soft_delete_user(
    dto: SoftDeleteUserDTO,
    handler: SoftDeleteUserHandler = Depends(get_soft_delete_user_handler),
    audit_email: str | None = Header(default=None, alias="X-User-Email"),
):
    """Borrado lógico: marca el usuario con deleted_at en MongoDB (se identifica por email)."""
    return orchestrate(
        handler.handle,
        dto,
        audit_email,
        response_builder=lambda msg: UserResponse(message=msg),
    )
