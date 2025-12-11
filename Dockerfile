# Dockerfile optimizado para Google Cloud Run
# Aplicación FastAPI con TensorFlow para predicción de medidas ambientales

# Usar imagen base de Python 3.10 slim (más ligera)
FROM python:3.10-slim

# Variables de entorno para optimizar Python y pip
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DEBIAN_FRONTEND=noninteractive

# Instalar dependencias del sistema necesarias para TensorFlow
# y herramientas básicas (curl para health checks)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    curl \
    unzip \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Crear directorio de trabajo
WORKDIR /app

# Copiar requirements.txt primero (para aprovechar cache de Docker)
COPY requirements.txt .

# Instalar dependencias de Python
# Usar --no-cache-dir para reducir tamaño de imagen
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copiar código de la aplicación
COPY app.py .
COPY model_utils.py .
COPY templates/ ./templates/
COPY static/ ./static/

# Copiar archivos de datos necesarios
COPY MedidasAmbientales.xlsx .
COPY label_names.json .

# Copiar archivos del modelo
# IMPORTANTE: Asegúrate de tener una carpeta 'modelo/' con:
# - best_bigru_fasttext.keras
# - tokenizer.pkl
# - thresholds_bigru_fasttext.npy
# - label_names.json (opcional, si no está en la raíz)
COPY modelo/ ./modelo/

# Variables de entorno por defecto
# Cloud Run inyecta PORT automáticamente, pero definimos un valor por defecto
ENV PORT=8080 \
    MODEL_DIR=/app/modelo \
    HOST=0.0.0.0

# Exponer puerto (Cloud Run usará PORT automáticamente)
EXPOSE 8080

# Health check endpoint (opcional, Cloud Run lo maneja automáticamente)
# Usar curl si está disponible, sino usar Python
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:${PORT}/api/health || exit 1

# Comando para iniciar la aplicación
# Cloud Run inyecta PORT como variable de entorno
# Usar exec para que uvicorn reciba señales correctamente
CMD exec uvicorn app:app --host ${HOST} --port ${PORT:-8080} --workers 1
