# Archivos de Configuración para Despliegue

Esta carpeta contiene archivos de configuración de ejemplo para diferentes plataformas de despliegue.

## Archivos Disponibles

### 1. `Dockerfile.ejemplo`
**Para**: Google Cloud Run, Fly.io, Railway (con Docker), cualquier plataforma con Docker

**Cómo usar**:
1. Copiar como `Dockerfile` (sin .ejemplo)
2. Ajustar rutas del modelo según tu configuración
3. Opción recomendada: Subir modelo a almacenamiento externo (Cloud Storage, S3, etc.) y descargarlo en build

**Ajustes necesarios**:
- Ruta del modelo (MODEL_DIR)
- Si el modelo es muy grande, considera descargarlo en runtime o usar volumen

### 2. `render.yaml.ejemplo`
**Para**: Render.com

**Cómo usar**:
1. Copiar como `render.yaml` en la raíz del proyecto
2. Subir a GitHub/GitLab
3. En Render dashboard, crear nuevo Web Service desde repo
4. Render detectará el archivo y usará la configuración

**Ajustes necesarios**:
- Plan (free, starter, standard) - recomendado: standard para TensorFlow
- Región más cercana a tus usuarios
- Ruta del modelo (puede necesitar disco persistente)

### 3. `railway.toml.ejemplo`
**Para**: Railway.app

**Cómo usar**:
1. Copiar como `railway.toml` en la raíz del proyecto
2. Subir a GitHub
3. En Railway, conectar repo
4. Railway usará esta configuración

**Ajustes necesarios**:
- Variables de entorno (configurar en dashboard)
- Recursos (RAM/CPU) configurar en dashboard

### 4. `fly.toml.ejemplo`
**Para**: Fly.io

**Cómo usar**:
1. Instalar CLI de Fly.io: `https://fly.io/docs/getting-started/installing-flyctl/`
2. Login: `fly auth login`
3. Inicializar: `fly launch` (esto creará fly.toml)
4. Reemplazar con el ejemplo y ajustar

**Ajustes necesarios**:
- Nombre de la app
- Región
- Recursos (memoria, CPU)

### 5. `cloudbuild.yaml.ejemplo`
**Para**: Google Cloud Run

**Cómo usar**:
1. Tener Google Cloud SDK instalado
2. Configurar proyecto: `gcloud config set project TU_PROJECT_ID`
3. Habilitar APIs necesarias: Cloud Build, Cloud Run
4. Subir Dockerfile y este archivo
5. Ejecutar: `gcloud builds submit --config=cloudbuild.yaml`

**Ajustes necesarios**:
- PROJECT_ID
- Región
- Memoria/CPU según necesidades

## Variables de Entorno Necesarias

Independientemente de la plataforma, necesitarás configurar:

### Requeridas
- `MODEL_DIR`: Ruta al directorio del modelo
  - Ejemplo: `/app/modelo` (en Docker)
  - Ejemplo: Variable desde plataforma

### Opcionales
- `PORT`: Puerto (generalmente lo asigna la plataforma)
- `PYTHONUNBUFFERED`: `1` (para logs en tiempo real)

## Preparación del Modelo

### Opción A: Incluir en Imagen Docker
- ⚠️ Imagen puede ser muy grande (>1 GB)
- ✅ Simple, todo junto
- **Ajustar Dockerfile**: Copiar modelo en build

### Opción B: Almacenamiento Externo (RECOMENDADO)
- ✅ Imagen Docker más pequeña
- ✅ Actualizar modelo sin rebuild
- ⚠️ Requiere configuración adicional

**Opciones de almacenamiento**:
- Google Cloud Storage (si usas Cloud Run)
- AWS S3 (si usas AWS)
- GitHub Releases (para modelos pequeños)
- Render Disks (si usas Render)

**Código de ejemplo para descargar modelo**:
```python
# En app.py o model_utils.py
import os
import urllib.request

MODEL_URL = os.getenv("MODEL_URL")  # URL del modelo
MODEL_DIR = os.getenv("MODEL_DIR", "/app/modelo")

if MODEL_URL and not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR, exist_ok=True)
    # Descargar modelo desde URL
    urllib.request.urlretrieve(MODEL_URL, f"{MODEL_DIR}/modelo.zip")
    # Extraer si es necesario
```

## Checklist Antes de Desplegar

- [ ] Código subido a GitHub/GitLab
- [ ] `requirements.txt` actualizado y probado localmente
- [ ] Rutas hardcodeadas cambiadas por variables de entorno
- [ ] Modelo y archivos necesarios preparados (o URL de descarga)
- [ ] Archivo de configuración de la plataforma elegida copiado y ajustado
- [ ] Variables de entorno listas
- [ ] Dockerfile creado (si la plataforma lo requiere)
- [ ] `.dockerignore` creado (si usas Docker)
- [ ] README actualizado con instrucciones de despliegue

## Próximos Pasos

1. **Elegir plataforma** según la guía `GUIA_DESPLIEGUE_SERVIDOR.md`
2. **Preparar archivos** según la plataforma elegida
3. **Configurar en plataforma** (crear cuenta, conectar repo)
4. **Desplegar** y probar
5. **Ajustar configuración** según necesidad (RAM, CPU, etc.)

## Notas Importantes

⚠️ **TensorFlow requiere mucha RAM**:
- Mínimo 2 GB RAM para operación estable
- Algunas plataformas tienen límites en tier gratuito
- Verifica que tu plan incluya suficiente RAM

⚠️ **Tamaño del Modelo**:
- Si el modelo es muy grande (>500 MB), considera almacenamiento externo
- Algunas plataformas limitan el tamaño del build

⚠️ **Cold Starts**:
- La primera carga del modelo puede tardar 10-30 segundos
- Considera mantener al menos una instancia activa (puede tener costo)

⚠️ **Variables de Entorno**:
- NUNCA subas credenciales o datos sensibles al código
- Usa siempre variables de entorno para configuración



