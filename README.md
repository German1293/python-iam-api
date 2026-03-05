kubectl apply -f mongo-pvc.yaml
kubectl apply -f mongo-deployment.yaml
kubectl apply -f mongo-service.yaml

kubectl apply -f fastapi-deployment.yaml
kubectl apply -f fastapi-service.yaml

kubectl apply -f ingress.yaml


```bash
project-root/
├── .vscode/
│ └── launch.json
├── .venv/ # Entorno virtual (opcional)
├── src/
│ ├── domain/ # Núcleo del dominio — lógica de negocio pura
│ │ ├── shared/ # Modelos / VOs / utilidades de dominio reutilizables
│ │ │ ├── email.py # Ej: Value Object Email
│ │ │ ├── base_entity.py # Entidad base común si aplicara
│ │ │ └── ... # Otros VOs o clases compartidas
│ │ │
│ │ ├── user/ # Dominio específico de User
│ │ │ └── entity.py # Entidad User (modelo de dominio)
│ │ ├── product/ # Si hay otra entidad, ejemplo Product
│ │ │ └── entity.py
│ │ └── ... # Otras entidades del dominio
│ │
│ ├── application/ # Casos de uso / lógica de aplicación
│ │ ├── user/ # Para entidad User
│ │ │ ├── dtos.py # DTOs para entrada/salida (Create, Update, Filters, etc.)
│ │ │ ├── use_cases/ # Operaciones CRUD / de negocio
│ │ │ │ ├── create_user.py
│ │ │ │ ├── get_user.py
│ │ │ ├── list_users.py
│ │ │ │ ├── update_user.py
│ │ │ │ └── delete_user.py
│ │ │ └── handlers.py # Handlers / adaptadores para los casos de uso
│ │ │
│ │ ├── product/ # Use-cases para Product (si aplica)
│ │ └── ... # Otras entidades/contextos
│ │
│ ├── infrastructure/ # Implementaciones concretas / ORM / persistencia / infra
│ │ ├── shared/ # Utilidades comunes de infraestructura
│ │ │ ├── base_model.py # Modelo base (timestamps, id genérico, mixins, etc.)
│ │ │ ├── db.py # Configuración de conexión / motor / sesión
│ │ │ └── orm_utils.py # Helpers comunes para ORM, mapeos, utilidades compartidas
│ │ │
│ │ ├── user/ # Infraestructura concreta para User
│ │ │ ├── models.py # Modelo ORM / tabla User
│ │ │ ├── repository_impl.py # Implementación concreta de UserRepository
│ │ │ └── mappers.py # Mapeo entre modelo DB ↔ entidad dominio
│ │ │
│ │ ├── product/ # Infraestructura para Product
│ │ │ ├── models.py
│ │ │ ├── repository_impl.py
│ │ │ └── mappers.py
│ │ │
│ │ └── ... # Otras entidades / contextos de infraestructura
│ │
│ ├── interface/ # Capa de presentación / API / UI / serialización
│ │ ├── user/ # Rutas / endpoints + schemas para User
│ │ │ ├── api.py # Endpoints (FastAPI routes) para User
│ │ │ └── schemas.py # Pydantic schemas para request/response User
│ │ │
│ │ ├── product/ # API + schemas para Product
│ │ └── ... # Otras entidades/contextos
│ │
│ └── main.py # Punto de entrada de la aplicación (FastAPI, routers, etc.)
│
└── requirements.txt # Dependencias del proyecto
```