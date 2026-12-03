# Imagen base ligera con Python
FROM python:3.12-slim

# Commit que se despliega (lo envía GitHub Actions) para ver en la API qué versión corre
ARG GIT_SHA=local
ENV GIT_SHA=${GIT_SHA} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

# Primero las dependencias para aprovechar la caché de capas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Después el código de la aplicación
COPY app ./app

# Usuario sin privilegios por seguridad
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]
