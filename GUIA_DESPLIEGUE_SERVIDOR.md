# Guía de Despliegue: Opciones de Plataformas para MONITA

Esta guía presenta las opciones de plataformas y servicios para desplegar MONITA en un servidor web accesible públicamente.

## Requisitos del Stack

**Tecnologías utilizadas**:
- Backend: FastAPI + Uvicorn (Python)
- Modelo ML: TensorFlow 2.13+ (requiere memoria RAM considerable)
- Procesamiento: NumPy, Pandas
- Frontend: HTML/CSS/JS estático (servido por FastAPI)
- Datos: Excel (MedidasAmbientales.xlsx) - se carga en memoria

**Requisitos de recursos estimados**:
- **RAM mínima**: 2 GB (para TensorFlow y modelo en memoria)
- **RAM recomendada**: 4 GB o más
- **CPU**: 2+ cores recomendados
- **Almacenamiento**: ~500 MB - 1 GB (modelo + código + dependencias)
- **Red**: Acceso para servir HTTP/HTTPS

**Consideraciones especiales**:
- El modelo se carga al inicio (tarda varios segundos)
- TensorFlow consume memoria considerable
- No requiere base de datos externa (todo en memoria/archivos)

---

## Opción 1: Render (RECOMENDADO para prototipos) ⭐

### Descripción
Plataforma PaaS moderna, fácil de usar, ideal para prototipos y proyectos académicos.

### Servicios Necesarios
- **Web Service** (aplicación principal)
  - Tipo: Python/Web Service
  - Build Command: `pip install -r requirements.txt`
  - Start Command: `uvicorn app:app --host 0.0.0.0 --port $PORT`

### Características
- ✅ **Tier gratuito disponible** (con limitaciones)
  - 512 MB RAM (puede ser insuficiente para TensorFlow)
  - Sleep después de 15 min de inactividad
- ✅ **Tier de pago**: $7/mes (Starter)
  - 512 MB RAM (muy justo para TensorFlow)
  - Sin sleep
- ✅ **Tier de pago**: $25/mes (Standard)
  - 2 GB RAM (adecuado)
  - Sin sleep
- ✅ HTTPS automático
- ✅ Despliegue desde GitHub/GitLab
- ✅ Logs en tiempo real
- ✅ Variables de entorno fáciles

### Limitaciones
- ⚠️ El tier gratuito puede tener problemas con TensorFlow (RAM insuficiente)
- ⚠️ Primera carga lenta (cold start)
- ⚠️ Tamaño máximo de build: 500 MB

### URL de Acceso
- Formato: `https://tu-app.onrender.com`
- Dominio personalizado: Disponible

**Ideal para**: Prototipos, proyectos académicos, demos rápidas

---

## Opción 2: Railway

### Descripción
Plataforma PaaS moderna con mejor rendimiento que Render en tier gratuito.

### Servicios Necesarios
- **Web Service** (aplicación Python)
  - Build: Automático detecta requirements.txt
  - Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`

### Características
- ✅ **Créditos gratuitos**: $5/mes gratis
  - Suficiente para un prototipo pequeño
  - ~$0.013/hora de uso
- ✅ **Tier de pago**: Desde $5/mes adicionales
  - Escalable según uso
  - Configuración de RAM/CPU
- ✅ HTTPS automático
- ✅ Despliegue desde GitHub
- ✅ Variables de entorno
- ✅ Mejor rendimiento que Render

### Limitaciones
- ⚠️ Créditos gratuitos limitados (se agotan rápido)
- ⚠️ Necesita configurar límites de recursos

### URL de Acceso
- Formato: `https://tu-app.railway.app`
- Dominio personalizado: Disponible

**Ideal para**: Prototipos con uso moderado

---

## Opción 3: Fly.io

### Descripción
Plataforma PaaS con mejor soporte para aplicaciones con mayor demanda de recursos.

### Servicios Necesarios
- **App** (configurada con fly.toml)
  - Configuración de recursos personalizable
  - Mejor control sobre RAM/CPU

### Características
- ✅ **Tier gratuito**: 3 apps compartidas, 256 MB RAM por VM
  - Puede ser insuficiente para TensorFlow
- ✅ **Tier de pago**: Desde ~$5-10/mes
  - 1-2 GB RAM dedicada
  - CPU dedicado opcional
- ✅ Mejor rendimiento que Render/Railway
- ✅ Despliegue global (múltiples regiones)
- ✅ HTTPS automático
- ✅ Variables de entorno
- ✅ Escalado horizontal posible

### Limitaciones
- ⚠️ Configuración más compleja (necesita fly.toml)
- ⚠️ Curva de aprendizaje mayor

### URL de Acceso
- Formato: `https://tu-app.fly.dev`
- Dominio personalizado: Disponible

**Ideal para**: Cuando necesitas más control y recursos

---

## Opción 4: Google Cloud Run

### Descripción
Servicio serverless de Google Cloud, paga por uso.

### Servicios Necesarios
- **Cloud Run** (container service)
  - Necesitas crear Dockerfile
  - Configuración de memoria/CPU

### Características
- ✅ **Tier gratuito**: 2 millones de requests/mes, 360k GB-segundos
  - Puede ser suficiente para prototipo
- ✅ **Pago por uso** después del free tier
  - ~$0.00002400 por GB-segundo
  - ~$0.00000250 por request
- ✅ Escalado automático (0 a N instancias)
- ✅ HTTPS automático
- ✅ Configuración de memoria (hasta 8 GB)
- ✅ Configuración de CPU (hasta 4 vCPU)

### Limitaciones
- ⚠️ Requiere Dockerfile
- ⚠️ Puede tener cold starts (primera petición lenta)
- ⚠️ Configuración más compleja
- ⚠️ Necesitas cuenta de Google Cloud

### URL de Acceso
- Formato: `https://tu-app-xxxxx-uc.a.run.app`
- Dominio personalizado: Disponible (configuración adicional)

**Ideal para**: Producción, alto tráfico, integración con Google Cloud

---

## Opción 5: AWS (Elastic Beanstalk o EC2)

### Descripción
Infraestructura completa de AWS con múltiples opciones.

### Opción A: Elastic Beanstalk (PaaS)

**Servicios Necesarios**:
- **Elastic Beanstalk** (aplicación Python)
  - Despliegue simple
  - Auto-scaling configurable

**Características**:
- ✅ Tier gratuito por 12 meses (t2.micro EC2)
  - 1 GB RAM (insuficiente para TensorFlow)
- ✅ Tier de pago: ~$15-30/mes (t3.small o t3.medium)
  - 2-4 GB RAM (adecuado)
- ✅ Escalado automático
- ✅ HTTPS con Certificate Manager
- ✅ Variables de entorno

**Limitaciones**:
- ⚠️ Configuración compleja
- ⚠️ Curva de aprendizaje
- ⚠️ Costos pueden escalar

### Opción B: EC2 (VPS tradicional)

**Servicios Necesarios**:
- **EC2 Instance** (Ubuntu/Amazon Linux)
  - Configuración manual completa
  - Más control

**Características**:
- ✅ Tier gratuito: t2.micro (1 año)
  - 1 GB RAM (insuficiente para TensorFlow)
- ✅ Instancias de pago: Desde ~$10/mes
  - t3.small: 2 GB RAM (~$15/mes)
  - t3.medium: 4 GB RAM (~$30/mes)
- ✅ Control total
- ✅ Puedes usar NGINX como reverse proxy

**Limitaciones**:
- ⚠️ Configuración manual completa
- ⚠️ Mantenimiento del servidor
- ⚠️ Necesitas configurar HTTPS manualmente

### URL de Acceso
- Formato: `http://tu-ip-publica:8000` o dominio personalizado
- HTTPS: Requiere configuración adicional

**Ideal para**: Control total, producción empresarial

---

## Opción 6: DigitalOcean App Platform

### Descripción
PaaS de DigitalOcean, similar a Render pero con mejor rendimiento.

### Servicios Necesarios
- **App** (Python service)
  - Build y deploy automático

### Características
- ✅ **Tier gratuito**: No disponible
- ✅ **Tier básico**: $5/mes
  - 512 MB RAM (puede ser insuficiente)
- ✅ **Tier estándar**: $12/mes
  - 1 GB RAM (muy justo para TensorFlow)
- ✅ **Tier profesional**: $24/mes
  - 2 GB RAM (adecuado)
- ✅ HTTPS automático
- ✅ Despliegue desde GitHub
- ✅ Variables de entorno

### Limitaciones
- ⚠️ Sin tier gratuito
- ⚠️ Más caro que alternativas

### URL de Acceso
- Formato: `https://tu-app.ondigitalocean.app`
- Dominio personalizado: Disponible

**Ideal para**: Si ya usas DigitalOcean

---

## Opción 7: VPS Tradicional (DigitalOcean, Linode, Vultr)

### Descripción
Servidor virtual privado con control total.

### Servicios Necesarios
- **Droplet/VPS** (Ubuntu 22.04 LTS recomendado)
  - 2 GB RAM mínimo, 4 GB recomendado
- **NGINX** (reverse proxy)
  - Para servir la app y manejar HTTPS
- **Certbot** (Let's Encrypt)
  - Para HTTPS gratuito

### Características
- ✅ **DigitalOcean**: Desde $12/mes (2 GB RAM)
- ✅ **Linode**: Desde $12/mes (2 GB RAM)
- ✅ **Vultr**: Desde $12/mes (2 GB RAM)
- ✅ Control total
- ✅ Configuración personalizada
- ✅ Múltiples apps en el mismo servidor

### Limitaciones
- ⚠️ Configuración manual completa
- ⚠️ Mantenimiento del servidor
- ⚠️ Necesitas conocimientos de administración de sistemas
- ⚠️ Seguridad depende de ti

### URL de Acceso
- Formato: `http://tu-ip:8000` o dominio personalizado
- HTTPS: Configuración manual con Let's Encrypt

**Ideal para**: Cuando necesitas control total y tienes experiencia

---

## Opción 8: Hugging Face Spaces (Solo si puedes adaptar)

### Descripción
Plataforma especializada en modelos de ML, pero requiere adaptación.

### Consideraciones
- ⚠️ Requiere adaptar la app a su formato (Gradio o Streamlit)
- ⚠️ Orientado más a demos de modelos que aplicaciones completas
- ✅ Gratis con recursos limitados
- ✅ HTTPS automático
- ✅ URL pública

**Ideal para**: Solo si estás dispuesto a reescribir el frontend

---

## Comparativa Rápida

| Plataforma | Dificultad | Costo/Mes | RAM Tier Básico | Ideal Para |
|------------|-----------|-----------|-----------------|------------|
| **Render** | ⭐ Fácil | $0-25 | 512 MB - 2 GB | Prototipos, demos |
| **Railway** | ⭐ Fácil | $0-10 | Variable | Prototipos |
| **Fly.io** | ⭐⭐ Media | $0-10 | 256 MB - 2 GB | Más control |
| **Cloud Run** | ⭐⭐ Media | $0-20 | Configurable | Producción |
| **AWS Beanstalk** | ⭐⭐⭐ Compleja | $15-30 | 2-4 GB | Empresarial |
| **DigitalOcean App** | ⭐ Fácil | $12-24 | 1-2 GB | Balance precio/rendimiento |
| **VPS (DigitalOcean)** | ⭐⭐⭐ Compleja | $12-24 | 2-4 GB | Control total |

---

## Recomendación por Caso de Uso

### Para Prototipo/Demo Rápido (TFM) 🎓
**Opción recomendada**: **Render (Tier Standard $25/mes)** o **Railway**
- ✅ Fácil configuración
- ✅ Despliegue rápido desde GitHub
- ✅ HTTPS automático
- ✅ Suficiente para demostrar funcionalidad
- ✅ Puedes cancelar después del TFM

**Alternativa gratuita**: **Google Cloud Run** (si el free tier es suficiente)
- ⚠️ Requiere más configuración (Dockerfile)
- ✅ Gratis para uso bajo

### Para Producción/Producción Real 🚀
**Opción recomendada**: **Google Cloud Run** o **Fly.io**
- ✅ Mejor rendimiento
- ✅ Escalado automático
- ✅ Pago por uso o costo fijo razonable
- ✅ Más confiable

### Para Aprendizaje/Control Total 📚
**Opción recomendada**: **VPS (DigitalOcean/Linode)**
- ✅ Control total
- ✅ Aprendes administración de servidores
- ✅ Puedes hostear múltiples proyectos
- ⚠️ Requiere más tiempo de configuración

---

## Checklist de Requisitos por Plataforma

### Para Cualquier Plataforma Necesitarás:

1. **Código en Git** (GitHub/GitLab)
   - ✅ Tu repositorio debe estar en GitHub/GitLab
   - ✅ requirements.txt actualizado
   - ✅ README.md con instrucciones

2. **Archivos del Modelo**
   - ⚠️ Subir modelo .keras, tokenizer.pkl, thresholds.npy
   - ⚠️ Ajustar rutas (usar variables de entorno)
   - ⚠️ Excel MedidasAmbientales.xlsx

3. **Variables de Entorno**
   - `MODEL_DIR`: Ruta al directorio del modelo
   - `PORT`: Puerto (generalmente lo asigna la plataforma)
   - Cualquier otra configuración

4. **Ajustes al Código**
   - Cambiar rutas hardcodeadas por variables de entorno
   - Asegurar que el puerto sea configurable
   - Verificar que archivos estáticos se sirvan correctamente

5. **Dockerfile** (para algunas plataformas)
   - Cloud Run, Fly.io, Railway pueden requerirlo
   - Define cómo construir y ejecutar la app

---

## Pasos Siguientes Recomendados

1. **Elegir plataforma** según tu caso de uso y presupuesto
2. **Preparar código**:
   - Subir a GitHub/GitLab
   - Ajustar rutas hardcodeadas
   - Crear variables de entorno
3. **Preparar archivos**:
   - Modelo, tokenizer, umbrales
   - Excel de medidas
4. **Crear Dockerfile** (si la plataforma lo requiere)
5. **Desplegar** siguiendo la documentación de la plataforma
6. **Probar** con la URL pública proporcionada
7. **Compartir URL** con evaluadores/profesores

---

## Notas Importantes

⚠️ **TensorFlow y Memoria**:
- TensorFlow consume mucha RAM
- El tier gratuito de muchas plataformas puede ser insuficiente
- Recomendado: mínimo 2 GB RAM para operación estable

⚠️ **Cold Starts**:
- En plataformas serverless, la primera petición puede tardar 10-30 segundos
- Esto es normal mientras carga el modelo

⚠️ **Límites de Tamaño**:
- Algunas plataformas limitan el tamaño del build
- Verifica que tu modelo + código no excedan los límites

⚠️ **Costo**:
- Muchas plataformas ofrecen tier gratuito limitado
- Para uso continuo de prototipo, considera presupuesto de $10-25/mes

---

**Recomendación Final**: Para un prototipo de TFM, empieza con **Render (tier Standard)** o **Railway** por su facilidad y precio razonable.



