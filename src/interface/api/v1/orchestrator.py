"""
Orquestador de endpoints: canaliza request → handler (caso de uso) → response.

Cada ruta recibe un DTO (o None en GET sin body), llama al handler correspondiente
y mapea excepciones de dominio/negocio a códigos HTTP de forma uniforme.
"""
from typing import Callable, TypeVar, Optional, Any
from fastapi import HTTPException

TRequest = TypeVar("TRequest")
TResult = TypeVar("TResult")


def orchestrate(
    handle_fn: Callable[..., TResult],
    *args: Any,
    response_builder: Optional[Callable[[TResult], Any]] = None,
    **kwargs: Any,
) -> Any:
    """
    Ejecuta el handler del caso de uso y convierte el resultado en respuesta HTTP.
    Mapea excepciones:
      - ValueError → 400 Bad Request (errores de dominio/validación)
      - Otras → 500 Internal Server Error

    Uso:
      # POST con body (ej: create user)
      return orchestrate(handler.handle, dto, response_builder=UserResponse)

      # GET sin body (ej: list users)
      return orchestrate(handler.handle, response_builder=UserListResponse)
    """
    try:
        result = handle_fn(*args, **kwargs)
        if response_builder is not None:
            return response_builder(result)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
