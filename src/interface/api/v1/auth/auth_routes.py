# src/interface/auth/routes.py

from fastapi import APIRouter, Request, HTTPException, Depends
from infrastructure.auth.saml_adapter import SamlAdapter
from application.auth.auth_with_saml_use_case import AuthWithSamlUseCase
from infrastructure.repositories.user.nosql_user_repository import NOSQLUserRepository  # o tu repo concreto
from application.auth.token_service import TokenService  # asume que lo implementaste

router = APIRouter()

@router.post("/saml/login/callback")
async def assertion_consumer(request: Request):
    # Convierte el request de FastAPI a dict que espera el adapter:
    req_dict = {
        "http_host": request.url.hostname,
        "script_name": request.url.path,
        "post_data": await request.form(),  # si viene como form
        "get_data": dict(request.query_params),
    }

    saml_adapter = SamlAdapter(idp_active={ ... })  # pasa la configuración IdP actual
    user_repo = NOSQLUserRepository(...)              # instancia concreta del repositorio usuario
    token_service = TokenService(...)              # instancia de servicio de tokens

    use_case = AuthWithSamlUseCase(saml_adapter, user_repo, token_service)

    try:
        tokens = use_case.execute(req_dict)
    except ValueError as err:
        raise HTTPException(status_code=401, detail=str(err))
 
    return {"access_token": tokens["access_token"], "refresh_token": tokens["refresh_token"]}
