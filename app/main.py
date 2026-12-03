"""API de tareas para el proyecto ordinario de Infraestructura y Cómputo en la Nube.

Se despliega en Amazon ECS (Express Mode, Fargate) mediante Docker y GitHub Actions.
"""
import os
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# Cambia estos dos valores en el video para demostrar el despliegue automático.
APP_VERSION = "1.1.0"
MENSAJE = "Versión 1.1.0: cambio desplegado automáticamente por GitHub Actions"

app = FastAPI(
    title="DevOps API AWS",
    description="API de tareas desplegada con Docker, Amazon ECR, Amazon ECS y GitHub Actions.",
    version=APP_VERSION,
)


class TareaEntrada(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=100)
    descripcion: str | None = Field(default=None, max_length=300)
    completada: bool = False


class Tarea(TareaEntrada):
    id: int


# Almacenamiento en memoria: suficiente para la demostración.
_tareas: dict[int, Tarea] = {
    1: Tarea(id=1, titulo="Crear Dockerfile", descripcion="Contenerizar la API", completada=True),
    2: Tarea(id=2, titulo="Configurar GitHub Actions", descripcion="CI/CD hacia AWS", completada=True),
    3: Tarea(id=3, titulo="Grabar video", descripcion="Demostrar el despliegue automático", completada=False),
}
_siguiente_id = 4


@app.get("/", tags=["Info"])
def inicio():
    """Información general del servicio y del commit desplegado."""
    return {
        "mensaje": MENSAJE,
        "version": APP_VERSION,
        "commit": os.getenv("GIT_SHA", "local"),
        "entorno": os.getenv("ENTORNO", "desarrollo"),
        "hora_servidor": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/health", tags=["Info"])
def health():
    """Chequeo de salud que usa AWS para saber si el contenedor responde."""
    return {"status": "ok"}


@app.get("/tareas", response_model=list[Tarea], tags=["Tareas"])
def listar_tareas():
    return list(_tareas.values())


@app.get("/tareas/{tarea_id}", response_model=Tarea, tags=["Tareas"])
def obtener_tarea(tarea_id: int):
    if tarea_id not in _tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return _tareas[tarea_id]


@app.post("/tareas", response_model=Tarea, status_code=status.HTTP_201_CREATED, tags=["Tareas"])
def crear_tarea(datos: TareaEntrada):
    global _siguiente_id
    tarea = Tarea(id=_siguiente_id, **datos.model_dump())
    _tareas[tarea.id] = tarea
    _siguiente_id += 1
    return tarea


@app.put("/tareas/{tarea_id}", response_model=Tarea, tags=["Tareas"])
def actualizar_tarea(tarea_id: int, datos: TareaEntrada):
    if tarea_id not in _tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    tarea = Tarea(id=tarea_id, **datos.model_dump())
    _tareas[tarea_id] = tarea
    return tarea


@app.delete("/tareas/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Tareas"])
def eliminar_tarea(tarea_id: int):
    if tarea_id not in _tareas:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    del _tareas[tarea_id]
