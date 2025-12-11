# Guía Específica: Desplegar MONITA en Google Cloud Run

## Pregunta 1: Dockerfile

✅ **Sí, he generado el Dockerfile** específico para MONITA. Se encuentra en:
- `Dockerfile` (archivo principal, listo para usar)

### Opciones para incluir el modelo:

**Opción A: Modelo dentro de la imagen Docker** (más simple)
- Descomentar en Dockerfile: `COPY modelo/ ./modelo/`
- Ventaja: Todo en un solo lugar
- Desventaja: Imagen más grande (>1 GB)

**Opción B: Modelo en Cloud Storage** (recomendado para modelos grandes)
- Subir modelo a Cloud Storage
- Descargar en runtime (usar script `download_model_from_gcs.sh`)
- Ventaja: Imagen más pequeña, modelo actualizable sin rebuild
- Desventaja: Configuración adicional

## Pregunta 2: ¿Se puede cancelar sin costo?

✅ **SÍ, Google Cloud Run permite cancelar sin costo** bajo ciertas condiciones:

### Condiciones del Free Tier (Nivel Gratuito)

**Siempre Gratis** (nunca expira):
- ✅ **2 millones de requests/mes** gratis
- ✅ **360,000 GB-segundos** de tiempo de ejecución gratis
- ✅ **180,000 vCPU-segundos** gratis
- ✅ **1 GB de tráfico de red egress** gratis/mes

**Lo que esto significa para MONITA**:
- Si tienes poco tráfico (prototipo), es probable que **nunca pagues nada**
- El free tier es **permanente**, no solo 12 meses como otros servicios

### Cancelación del Servicio

**Puedes "pausar" o eliminar el servicio sin costo**:

1. **Pausar el servicio**:
   - En Cloud Run Console, puedes reducir a 0 instancias mínimas
   - No se cobra mientras no haya requests
   - Se reanuda automáticamente cuando llegue un request

2. **Eliminar el servicio**:
   - Puedes eliminar completamente el servicio
   - **No hay costo** de mantener servicios eliminados
   - Puedes recrearlo cuando lo necesites

3. **Configurar límites de presupuesto**:
   - Puedes configurar alertas de presupuesto
   - Configurar límite de $0 para evitar cobros inesperados

### Costos Reales Esperados (después del free tier)

Para uso típico de prototipo (100-500 requests/día):

**Memoria**: 2 GB (mínimo para TensorFlow)
- $0.00000250 por GB-segundo
- 100 requests/día × 30 días = 3,000 requests/mes
- Tiempo estimado: ~5 segundos por request (incluye cold start ocasional)
- 3,000 × 5s × 2GB = 30,000 GB-segundos
- **Costo**: Gratis (dentro de los 360k GB-segundos gratis)

**Requests**:
- $0.00000040 por request
- 3,000 requests × $0.00000040 = $0.0012
- **Costo**: $0.0012 (menos de 1 centavo)

**Costo total estimado para prototipo**: **$0 - $0.50/mes**

### Para Uso Más Intensivo

Si tienes más tráfico y excedes el free tier:
- **Ejemplo**: 10,000 requests/mes, 2 GB RAM
- Costo estimado: **$1-3/mes**

## Pasos para Desplegar en Cloud Run

### Paso 1: Preparar Archivos

1. **Asegúrate de tener**:
   - ✅ `Dockerfile` (ya creado)
   - ✅ `.dockerignore` (ya creado)
   - ✅ Código en GitHub o local
   - ✅ Archivos del modelo

2. **Decide dónde poner el modelo**:
   - **Opción A**: Copiar a carpeta `modelo/` en tu proyecto
   - **Opción B**: Subir a Cloud Storage (más profesional)

### Paso 2: Configurar Google Cloud

1. **Crear cuenta/proyecto**:
   ```bash
   # Instalar Google Cloud SDK
   # https://cloud.google.com/sdk/docs/install
   
   # Login
   gcloud auth login
   
   # Crear proyecto
   gcloud projects create monita-app --name="MONITA"
   
   # Configurar proyecto por defecto
   gcloud config set project monita-app
   ```

2. **Habilitar APIs necesarias**:
   ```bash
   gcloud services enable cloudbuild.googleapis.com
   gcloud services enable run.googleapis.com
   gcloud services enable storage-api.googleapis.com  # Si usas Cloud Storage
   ```

### Paso 3: Construir y Desplegar

**Método A: Desde código local** (recomendado para empezar)
```bash
# Desde el directorio de la app
cd App

# Construir imagen
gcloud builds submit --tag gcr.io/tu-project-id/monita

# Desplegar a Cloud Run
gcloud run deploy monita \
  --image gcr.io/tu-project-id/monita \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi \
  --cpu 2 \
  --timeout 300 \
  --max-instances 10 \
  --set-env-vars "MODEL_DIR=/app/modelo"
```

**Método B: Desde GitHub** (más automatizado)
1. Conectar repositorio en Cloud Build
2. Crear trigger de build automático
3. Cada push a main despliega automáticamente

### Paso 4: Configurar Variables de Entorno

En Cloud Run Console → Tu servicio → Variables de entorno:

```
MODEL_DIR=/app/modelo
PORT=8080
PYTHONUNBUFFERED=1
```

Si usas Cloud Storage:
```
GCS_MODEL_BUCKET=tu-bucket-name
MODEL_PATH=monita/
```

### Paso 5: Obtener URL Pública

Después del despliegue, Cloud Run te dará una URL:
```
https://monita-xxxxx-uc.a.run.app
```

Esta URL es pública y la puedes compartir con otros.

## Optimizaciones Recomendadas

### 1. Reducir Cold Starts

**Problema**: Primera petición puede tardar 10-30 segundos (carga del modelo)

**Soluciones**:
```bash
# Mantener al menos 1 instancia siempre activa
gcloud run services update monita \
  --min-instances 1 \
  --region us-central1
```

⚠️ **Nota**: Esto tiene un costo pequeño (~$7-10/mes) porque mantiene instancia activa

**Alternativa gratuita**: Aceptar cold start en primeras peticiones (típicamente solo la primera del día)

### 2. Usar Cloud Storage para Modelo (Recomendado)

**Ventajas**:
- Imagen Docker más pequeña (<500 MB vs >1 GB)
- Puedes actualizar modelo sin rebuild completo
- Mejor gestión de versiones

**Pasos**:
```bash
# Crear bucket
gsutil mb -l us-central1 gs://tu-bucket-models

# Subir modelo
gsutil -m cp -r modelo/* gs://tu-bucket-models/monita/

# Configurar permisos
gsutil iam ch allUsers:objectViewer gs://tu-bucket-models
```

Luego modificar Dockerfile para descargar en runtime.

### 3. Configurar Límite de Presupuesto

**Importante**: Para evitar sorpresas

```bash
# En Cloud Console
# Billing → Budgets & alerts → Create Budget
# Configurar:
# - Límite: $5/mes (o el que prefieras)
# - Alertas: 50%, 90%, 100%
# - Acción: Enviar email
```

## Pausar/Cancelar Servicio

### Pausar Temporalmente (sin eliminar)

```bash
# Reducir a 0 instancias mínimas
gcloud run services update monita \
  --min-instances 0 \
  --max-instances 0 \
  --region us-central1
```

**Costo**: $0 (no hay requests, no hay carga)

**Reactivar**:
```bash
# Volver a configuración normal
gcloud run services update monita \
  --min-instances 0 \
  --max-instances 10 \
  --region us-central1
```

### Eliminar Servicio Completamente

```bash
# Eliminar servicio
gcloud run services delete monita --region us-central1

# Eliminar imágenes de Container Registry (opcional, ahorra storage)
gcloud container images delete gcr.io/tu-project-id/monita
```

**Costo**: $0 (nada que mantener)

### Eliminar Proyecto Completo

```bash
# CUIDADO: Esto elimina TODO en el proyecto
gcloud projects delete tu-project-id
```

**Costo**: $0

## Resumen de Costos

### Para Prototipo de TFM:

**Escenario 1: Uso bajo (100-500 requests/día)**
- Free tier cubre todo
- **Costo**: $0/mes ✅

**Escenario 2: Uso moderado (2000-5000 requests/día)**
- Puede exceder free tier ligeramente
- **Costo**: $1-5/mes

**Escenario 3: Con instancia siempre activa (sin cold starts)**
- Free tier + instancia mínima
- **Costo**: $7-12/mes

### Cancelación:
- ✅ **Puedes pausar**: $0/mes
- ✅ **Puedes eliminar**: $0/mes
- ✅ **Puedes eliminar proyecto**: $0/mes
- ✅ **No hay costos ocultos de cancelación**

## Checklist Final

- [ ] Dockerfile revisado y ajustado
- [ ] Modelo preparado (en carpeta modelo/ o Cloud Storage)
- [ ] Google Cloud SDK instalado
- [ ] Proyecto creado en Google Cloud
- [ ] APIs habilitadas
- [ ] Imagen construida y desplegada
- [ ] URL pública obtenida
- [ ] Variables de entorno configuradas
- [ ] Probado con navegador
- [ ] Presupuesto configurado (opcional pero recomendado)

---

**Respuesta Directa a tus Preguntas**:

1. ✅ **Dockerfile generado**: `Dockerfile` listo para usar
2. ✅ **Cancelación sin costo**: SÍ, puedes pausar o eliminar cuando quieras sin costo

¡Listo para desplegar! 🚀



