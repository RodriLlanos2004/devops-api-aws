# DevOps API AWS

API de tareas en **FastAPI** que se despliega automáticamente en **Amazon ECS (Express Mode, Fargate)**.
Cada `push` a `main` ejecuta GitHub Actions: corre las pruebas, construye la imagen Docker,
la sube a **Amazon ECR** y actualiza el contenedor en ECS.

> El proyecto se planeó para Azure (ACR + Web App for Containers). La suscripción Azure for Students
> de la universidad tenía una directiva que bloqueaba la creación de recursos, por lo que, con
> autorización del profesor, se implementó el equivalente en AWS: ACR → Amazon ECR y
> Web App for Containers → Amazon ECS Express Mode.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Mensaje, versión y commit desplegado |
| GET | `/health` | Chequeo de salud |
| GET | `/tareas` | Lista de tareas |
| GET | `/tareas/{id}` | Una tarea |
| POST | `/tareas` | Crear tarea |
| PUT | `/tareas/{id}` | Actualizar tarea |
| DELETE | `/tareas/{id}` | Eliminar tarea |

Documentación interactiva: `/docs`

## Correr en local

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (en Mac/Linux: source .venv/bin/activate)
pip install -r requirements-dev.txt
pytest -v
uvicorn app.main:app --reload
```

## Con Docker

```bash
docker build -t devops-api:1.0 .
docker run -p 8080:8000 devops-api:1.0
```

## Secrets de GitHub requeridos

GitHub Actions entra a AWS con **OIDC** (sin contraseñas ni llaves de acceso). Los secrets solo guardan
identificadores de roles:

`AWS_ROLE_ARN`, `ECS_EXECUTION_ROLE_ARN`, `ECS_INFRASTRUCTURE_ROLE_ARN`
