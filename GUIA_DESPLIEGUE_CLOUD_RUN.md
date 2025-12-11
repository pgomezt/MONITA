# Guía Completa: Desplegar MONITA en Google Cloud Run

Esta guía te llevará paso a paso para desplegar tu aplicación MONITA en Google Cloud Run.

## 📋 Tabla de Contenidos

1. [Prerrequisitos](#prerrequisitos)
2. [Preparación del Proyecto](#preparación-del-proyecto)
3. [Configuración de Google Cloud](#configuración-de-google-cloud)
4. [Preparar el Modelo](#preparar-el-modelo)
5. [Construir y Desplegar](#construir-y-desplegar)
6. [Configuración Avanzada](#configuración-avanzada)
7. [Verificación y Pruebas](#verificación-y-pruebas)
8. [Gestión de Costos](#gestión-de-costos)
9. [Solución de Problemas](#solución-de-problemas)

---

## Prerrequisitos

### 1. Instalar Google Cloud SDK

**Windows:**
1. Descarga el instalador desde: https://cloud.google.com/sdk/docs/install
2. Ejecuta el instalador y sigue las instrucciones
3. Abre PowerShell o CMD y verifica la instalación:
   ```powershell
   gcloud --version
   ```

**Linux/Mac:**
```bash
# Descargar e instalar
curl https://sdk.cloud.google.com | bash
exec -l $SHELL

# Verificar
gcloud --version
```

### 2. Verificar que tienes:
- ✅ Cuenta de Google (Gmail)
- ✅ Acceso a internet
- ✅ Archivos del modelo listos (ver sección siguiente)

---

## Preparación del Proyecto

### Paso 1: Verificar Estructura de Archivos

Asegúrate de que tu proyecto tenga esta estructura:

```
App/
├── app.py
├── model_utils.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── templates/
│   └── index.html
├── static/
│   ├── app.js
│   ├── style.css
│   └── monita_logo.png
├── MedidasAmbientales.xlsx
├── label_names.json
└── modelo/                    # ⚠️ IMPORTANTE: Crear esta carpeta
    ├── best_bigru_fasttext.keras
    ├── tokenizer.pkl
    ├── thresholds_bigru_fasttext.npy
    └── label_names.json (opcional)
```

### Paso 2: Preparar Carpeta del Modelo

**IMPORTANTE:** Necesitas crear una carpeta `modelo/` en tu proyecto con los archivos del modelo.

1. **Crear carpeta:**
   ```powershell
   # En Windows PowerShell, desde el directorio App/
   mkdir modelo
   ```

2. **Copiar archivos del modelo:**
   - Copia `best_bigru_fasttext.keras` a `modelo/`
   - Copia `tokenizer.pkl` a `modelo/`
   - Copia `thresholds_bigru_fasttext.npy` a `modelo/`
   - (Opcional) Copia `label_names.json` a `modelo/` si prefieres tenerlo ahí

3. **Verificar que los archivos estén:**
   ```powershell
   dir modelo
   ```

### Paso 3: Verificar Dockerfile

El Dockerfile ya está optimizado para Cloud Run. Verifica que:
- ✅ Usa Python 3.10-slim
- ✅ Instala todas las dependencias
- ✅ Copia los archivos necesarios
- ✅ Expone el puerto 8080
- ✅ Usa la variable de entorno PORT

---

## Configuración de Google Cloud

### Paso 1: Iniciar Sesión

```powershell
# Iniciar sesión en Google Cloud
gcloud auth login

# Esto abrirá tu navegador para autenticarte
```

### Paso 2: Crear un Proyecto

```powershell
# Crear nuevo proyecto (elige un ID único)
gcloud projects create monita-tfm --name="MONITA TFM"

# Configurar como proyecto por defecto
gcloud config set project monita-tfm

# Verificar proyecto actual
gcloud config get-value project
```

**Nota:** El ID del proyecto debe ser único globalmente. Si `monita-tfm` ya existe, usa otro como `monita-tfm-2024` o `monita-paulo`.

### Paso 3: Habilitar APIs Necesarias

```powershell
# Habilitar Cloud Build (para construir imágenes)
gcloud services enable cloudbuild.googleapis.com

# Habilitar Cloud Run (para desplegar)
gcloud services enable run.googleapis.com

# Habilitar Container Registry (para almacenar imágenes)
gcloud services enable containerregistry.googleapis.com

# Verificar APIs habilitadas
gcloud services list --enabled
```

### Paso 4: Configurar Facturación (si es necesario)

**IMPORTANTE:** Cloud Run tiene un tier gratuito generoso, pero necesitas una cuenta de facturación activa.

1. Ve a: https://console.cloud.google.com/billing
2. Si no tienes cuenta de facturación, créala
3. Asocia tu proyecto con la cuenta de facturación

**Nota sobre costos:** El free tier incluye:
- 2 millones de requests/mes gratis
- 360,000 GB-segundos gratis
- 180,000 vCPU-segundos gratis

Para un prototipo de TFM, es muy probable que **nunca pagues nada**.

---

## Preparar el Modelo

Tienes dos opciones para manejar el modelo:

### Opción A: Modelo en la Imagen Docker (Recomendado para empezar)

**Ventajas:**
- ✅ Más simple
- ✅ Todo en un solo lugar
- ✅ No requiere configuración adicional

**Desventajas:**
- ⚠️ Imagen más grande (puede ser >1 GB)
- ⚠️ Rebuild necesario para actualizar modelo

**Pasos:**
1. Ya deberías tener la carpeta `modelo/` con los archivos
2. El Dockerfile ya copia esta carpeta automáticamente
3. ¡Listo! No necesitas hacer nada más

### Opción B: Modelo en Cloud Storage (Recomendado para producción)

**Ventajas:**
- ✅ Imagen Docker más pequeña
- ✅ Puedes actualizar modelo sin rebuild
- ✅ Mejor gestión de versiones

**Desventajas:**
- ⚠️ Configuración más compleja
- ⚠️ Requiere descargar modelo en runtime

**Pasos (si eliges esta opción):**

1. **Crear bucket en Cloud Storage:**
   ```powershell
   # Crear bucket (elige un nombre único)
   gsutil mb -l us-central1 gs://monita-models-tfm
   ```

2. **Subir archivos del modelo:**
   ```powershell
   # Subir todos los archivos del modelo
   gsutil -m cp modelo/* gs://monita-models-tfm/monita/
   ```

3. **Configurar permisos (para que Cloud Run pueda leer):**
   ```powershell
   # Dar permisos de lectura a Cloud Run
   gsutil iam ch allUsers:objectViewer gs://monita-models-tfm
   ```

4. **Modificar Dockerfile:** Necesitarías modificar el Dockerfile para descargar el modelo en runtime (ver script `download_model_from_gcs.sh`).

**Para esta guía, usaremos la Opción A (más simple).**

---

## Construir y Desplegar

### Método 1: Desde Código Local (Recomendado para empezar)

#### Paso 1: Navegar al Directorio del Proyecto

```powershell
# Asegúrate de estar en el directorio App/
cd C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App
```

#### Paso 2: Construir la Imagen Docker

```powershell
# Reemplaza 'monita-tfm' con tu PROJECT_ID
gcloud builds submit --tag gcr.io/monita-tfm/monita
```

**Esto puede tardar 5-15 minutos** la primera vez. Cloud Build:
1. Sube tus archivos a Cloud Build
2. Construye la imagen Docker
3. La guarda en Container Registry

**Nota:** Si tienes un modelo grande, esto puede tardar más.

#### Paso 3: Desplegar a Cloud Run

```powershell
gcloud run deploy monita \
  --image gcr.io/monita-tfm/monita \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi \
  --cpu 2 \
  --timeout 300 \
  --max-instances 10 \
  --min-instances 0 \
  --set-env-vars "MODEL_DIR=/app/modelo"
```

**Explicación de parámetros:**
- `--image`: Imagen que acabamos de construir
- `--platform managed`: Cloud Run gestionado (no GKE)
- `--region us-central1`: Región donde se desplegará
- `--allow-unauthenticated`: Permite acceso público (sin autenticación)
- `--memory 2Gi`: 2 GB de RAM (mínimo recomendado para TensorFlow)
- `--cpu 2`: 2 CPUs
- `--timeout 300`: 5 minutos máximo por request (importante para cold start)
- `--max-instances 10`: Máximo 10 instancias simultáneas
- `--min-instances 0`: Permite escalar a 0 (ahorra costos)
- `--set-env-vars`: Variable de entorno para la ruta del modelo

#### Paso 4: Obtener la URL

Después del despliegue, Cloud Run te mostrará la URL:

```
Service [monita] revision [monita-00001-abc] has been deployed and is serving 100 percent of traffic.
Service URL: https://monita-xxxxx-uc.a.run.app
```

**¡Guarda esta URL!** Es la URL pública de tu aplicación.

### Método 2: Usando Cloud Build (Más Automatizado)

Si prefieres usar un archivo de configuración:

1. **Crear archivo `cloudbuild.yaml`:**
   ```yaml
   steps:
     - name: 'gcr.io/cloud-builders/docker'
       args: ['build', '-t', 'gcr.io/$PROJECT_ID/monita', '.']
     
     - name: 'gcr.io/cloud-builders/docker'
       args: ['push', 'gcr.io/$PROJECT_ID/monita']
     
     - name: 'gcr.io/google.com/cloudsdktool/cloud-sdk'
       entrypoint: gcloud
       args:
         - 'run'
         - 'deploy'
         - 'monita'
         - '--image'
         - 'gcr.io/$PROJECT_ID/monita'
         - '--region'
         - 'us-central1'
         - '--platform'
         - 'managed'
         - '--allow-unauthenticated'
         - '--memory'
         - '2Gi'
         - '--cpu'
         - '2'
         - '--timeout'
         - '300'
         - '--max-instances'
         - '10'
         - '--set-env-vars'
         - 'MODEL_DIR=/app/modelo'

   images:
     - 'gcr.io/$PROJECT_ID/monita'
   ```

2. **Ejecutar build:**
   ```powershell
   gcloud builds submit --config cloudbuild.yaml
   ```

---

## Configuración Avanzada

### Variables de Entorno

Puedes configurar variables de entorno adicionales:

```powershell
gcloud run services update monita \
  --region us-central1 \
  --update-env-vars "MODEL_DIR=/app/modelo,PYTHONUNBUFFERED=1"
```

### Reducir Cold Starts (Opcional)

**Problema:** La primera petición puede tardar 10-30 segundos (carga del modelo).

**Solución:** Mantener al menos 1 instancia siempre activa:

```powershell
gcloud run services update monita \
  --region us-central1 \
  --min-instances 1
```

**⚠️ Nota:** Esto tiene un costo (~$7-10/mes) porque mantiene una instancia activa 24/7.

**Alternativa gratuita:** Aceptar el cold start (solo afecta la primera petición después de inactividad).

### Aumentar Recursos (si es necesario)

Si tu aplicación necesita más recursos:

```powershell
gcloud run services update monita \
  --region us-central1 \
  --memory 4Gi \
  --cpu 4
```

### Configurar Límites de Presupuesto

**IMPORTANTE:** Configura alertas de presupuesto para evitar sorpresas.

1. Ve a: https://console.cloud.google.com/billing/budgets
2. Click en "Create Budget"
3. Configura:
   - **Límite:** $5/mes (o el que prefieras)
   - **Alertas:** 50%, 90%, 100%
   - **Acción:** Enviar email

---

## Verificación y Pruebas

### Paso 1: Verificar que la Aplicación Está Corriendo

1. **Abrir la URL en el navegador:**
   ```
   https://monita-xxxxx-uc.a.run.app
   ```

2. **Verificar endpoint de salud:**
   ```
   https://monita-xxxxx-uc.a.run.app/api/health
   ```

   Deberías ver algo como:
   ```json
   {
     "status": "healthy",
     "model_info": {
       "max_len": 400,
       "vocab_size": 30000,
       "num_labels": 123,
       "model_loaded": true,
       ...
     }
   }
   ```

3. **Verificar información del modelo:**
   ```
   https://monita-xxxxx-uc.a.run.app/api/info
   ```

### Paso 2: Probar una Predicción

**Desde el navegador:**
1. Ve a la URL principal
2. Ingresa un texto de prueba
3. Click en "Predecir"

**Desde la línea de comandos (PowerShell):**
```powershell
# Probar endpoint de predicción
$body = @{
    text = "Construcción de carretera rural con impacto en bosque nativo"
} | ConvertTo-Json

Invoke-RestMethod -Uri "https://monita-xxxxx-uc.a.run.app/api/predict" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

**Desde Python:**
```python
import requests

url = "https://monita-xxxxx-uc.a.run.app/api/predict"
data = {
    "text": "Construcción de carretera rural con impacto en bosque nativo"
}

response = requests.post(url, json=data)
print(response.json())
```

### Paso 3: Ver Logs

```powershell
# Ver logs en tiempo real
gcloud run services logs tail monita --region us-central1

# Ver últimas 50 líneas
gcloud run services logs read monita --region us-central1 --limit 50
```

---

## Gestión de Costos

### Ver Uso Actual

1. Ve a: https://console.cloud.google.com/run
2. Selecciona tu servicio `monita`
3. Click en "Metrics" para ver uso

### Pausar el Servicio (Sin Eliminar)

Si no vas a usar el servicio por un tiempo:

```powershell
# Reducir a 0 instancias (no se cobra nada)
gcloud run services update monita \
  --region us-central1 \
  --min-instances 0 \
  --max-instances 0
```

**Costo:** $0 (no hay requests, no hay carga)

**Reactivar:**
```powershell
gcloud run services update monita \
  --region us-central1 \
  --min-instances 0 \
  --max-instances 10
```

### Eliminar el Servicio

Si ya no necesitas el servicio:

```powershell
# Eliminar servicio
gcloud run services delete monita --region us-central1

# (Opcional) Eliminar imagen de Container Registry
gcloud container images delete gcr.io/monita-tfm/monita
```

**Costo:** $0 (nada que mantener)

### Estimación de Costos

**Para un prototipo de TFM (uso bajo):**
- 100-500 requests/día
- **Costo estimado:** $0/mes (dentro del free tier) ✅

**Para uso moderado:**
- 2,000-5,000 requests/día
- **Costo estimado:** $1-5/mes

**Con instancia siempre activa (sin cold starts):**
- **Costo adicional:** ~$7-10/mes

---

## Solución de Problemas

### Problema 1: Error "Model not loaded"

**Síntomas:** El endpoint `/api/health` muestra `"status": "model_not_loaded"`

**Soluciones:**
1. Verificar que los archivos del modelo estén en `modelo/`
2. Verificar logs:
   ```powershell
   gcloud run services logs read monita --region us-central1
   ```
3. Verificar variable de entorno `MODEL_DIR`:
   ```powershell
   gcloud run services describe monita --region us-central1
   ```

### Problema 2: Error 502 Bad Gateway

**Síntomas:** La aplicación no responde

**Soluciones:**
1. Verificar logs para ver el error específico
2. Aumentar timeout:
   ```powershell
   gcloud run services update monita \
     --region us-central1 \
     --timeout 600
   ```
3. Aumentar memoria:
   ```powershell
   gcloud run services update monita \
     --region us-central1 \
     --memory 4Gi
   ```

### Problema 3: Cold Start Muy Lento

**Síntomas:** Primera petición tarda 30+ segundos

**Soluciones:**
1. Mantener instancia activa (ver sección "Reducir Cold Starts")
2. Optimizar carga del modelo (cargar en startup, no en primera petición)
3. Usar Cloud Storage para modelo (descarga más rápida)

### Problema 4: Error de Permisos

**Síntomas:** Error al construir o desplegar

**Soluciones:**
1. Verificar que las APIs estén habilitadas:
   ```powershell
   gcloud services list --enabled
   ```
2. Verificar permisos de la cuenta:
   ```powershell
   gcloud auth list
   ```

### Problema 5: Imagen Demasiado Grande

**Síntomas:** Build falla o es muy lento

**Soluciones:**
1. Verificar `.dockerignore` (debe excluir archivos innecesarios)
2. Usar Cloud Storage para el modelo (Opción B)
3. Optimizar Dockerfile (usar multi-stage build si es necesario)

### Ver Logs Detallados

```powershell
# Logs en tiempo real
gcloud run services logs tail monita --region us-central1

# Logs con más detalles
gcloud run services logs read monita --region us-central1 --limit 100

# Filtrar por nivel
gcloud run services logs read monita --region us-central1 | Select-String "ERROR"
```

---

## Comandos Útiles de Referencia

### Ver Información del Servicio

```powershell
# Ver configuración actual
gcloud run services describe monita --region us-central1

# Ver URL del servicio
gcloud run services describe monita --region us-central1 --format="value(status.url)"
```

### Actualizar Servicio

```powershell
# Reconstruir y redesplegar
gcloud builds submit --tag gcr.io/monita-tfm/monita
gcloud run deploy monita \
  --image gcr.io/monita-tfm/monita \
  --region us-central1
```

### Ver Métricas

```powershell
# Ver uso de recursos
gcloud run services describe monita --region us-central1
```

---

## Checklist Final

Antes de considerar el despliegue completo:

- [ ] Google Cloud SDK instalado y configurado
- [ ] Proyecto creado en Google Cloud
- [ ] APIs habilitadas (Cloud Build, Cloud Run, Container Registry)
- [ ] Carpeta `modelo/` creada con todos los archivos
- [ ] Dockerfile verificado
- [ ] Imagen construida exitosamente
- [ ] Servicio desplegado en Cloud Run
- [ ] URL pública obtenida y funcionando
- [ ] Endpoint `/api/health` responde correctamente
- [ ] Endpoint `/api/predict` funciona con texto de prueba
- [ ] Logs revisados (sin errores críticos)
- [ ] Presupuesto configurado (opcional pero recomendado)

---

## Siguientes Pasos

Una vez que tu aplicación esté desplegada:

1. **Compartir la URL** con tus evaluadores o usuarios
2. **Documentar la API** (ya está disponible en `/docs` gracias a FastAPI)
3. **Monitorear uso** en Cloud Console
4. **Configurar alertas** si es necesario

---

## Recursos Adicionales

- **Documentación oficial de Cloud Run:** https://cloud.google.com/run/docs
- **Pricing Calculator:** https://cloud.google.com/products/calculator
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **Cloud Run Best Practices:** https://cloud.google.com/run/docs/tips

---

## Soporte

Si encuentras problemas:

1. Revisa los logs: `gcloud run services logs read monita --region us-central1`
2. Verifica la documentación oficial de Cloud Run
3. Revisa esta guía en la sección "Solución de Problemas"

---

¡Felicitaciones! 🎉 Tu aplicación MONITA debería estar ahora desplegada en Google Cloud Run.

**URL de tu aplicación:** `https://monita-xxxxx-uc.a.run.app`


