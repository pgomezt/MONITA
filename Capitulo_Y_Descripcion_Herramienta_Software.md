# Capítulo Y - Descripción de la Herramienta Software Desarrollada

## Y.1. Introducción

Este capítulo presenta la descripción detallada de la herramienta software MONITA desarrollada, incluyendo el proceso de desarrollo, las fases e hitos del proyecto, la arquitectura del sistema, y una descripción de la interfaz de usuario. La herramienta implementa una aplicación web completa que integra un modelo de deep learning pre-entrenado para la predicción de medidas de mitigación ambiental.

## Y.2. Proceso de Desarrollo

### Y.2.1. Metodología

El desarrollo de MONITA siguió un enfoque iterativo e incremental, adaptado a las características del proyecto:

1. **Análisis y diseño inicial**: Identificación de componentes principales (backend, frontend, integración con modelo)
2. **Desarrollo incremental**: Implementación por capas (modelo → backend → frontend)
3. **Integración y pruebas**: Integración de componentes y pruebas funcionales
4. **Refinamiento**: Mejoras de UI/UX y optimizaciones

### Y.2.2. Fases del Proceso de Desarrollo

#### Fase 1: Análisis y Diseño de Arquitectura
**Objetivo**: Definir la arquitectura general del sistema y los componentes principales.

**Actividades realizadas**:
- Análisis de los artefactos del modelo (archivo .keras, tokenizer.pkl, umbrales.npy)
- Diseño de la arquitectura cliente-servidor
- Definición de la API REST
- Diseño de la estructura de datos para enriquecimiento de resultados

**Hito**: Arquitectura definida y documentada

#### Fase 2: Desarrollo del Backend
**Objetivo**: Implementar el servidor FastAPI con la lógica de negocio y la integración con el modelo.

**Actividades realizadas**:
- Configuración del proyecto FastAPI
- Implementación del módulo `model_utils.py` para carga y uso del modelo
- Implementación de endpoints de la API (`/api/predict`, `/api/health`, `/api/info`)
- Integración con la base de datos de medidas (Excel)
- Implementación de validación de entrada y manejo de errores
- Configuración de logging

**Hito**: Backend funcional con predicciones operativas

#### Fase 3: Desarrollo del Frontend
**Objetivo**: Crear la interfaz web intuitiva para los usuarios.

**Actividades realizadas**:
- Diseño de la interfaz HTML con Bootstrap
- Implementación de estilos CSS personalizados
- Desarrollo de la lógica JavaScript para comunicación con la API
- Implementación de validación en el cliente
- Desarrollo de contadores en tiempo real (caracteres/palabras)
- Implementación de indicadores de carga y feedback visual

**Hito**: Interfaz web completa y funcional

#### Fase 4: Integración y Pruebas
**Objetivo**: Integrar todos los componentes y verificar el funcionamiento end-to-end.

**Actividades realizadas**:
- Integración backend-frontend
- Pruebas de flujo completo (entrada → procesamiento → salida)
- Pruebas de casos límite (textos largos, textos vacíos, parámetros inválidos)
- Verificación de enriquecimiento de resultados con base de datos
- Pruebas de usabilidad básicas

**Hito**: Sistema integrado y probado

#### Fase 5: Refinamiento y Documentación
**Objetivo**: Mejorar la experiencia de usuario y documentar el sistema.

**Actividades realizadas**:
- Mejoras de UI/UX (animaciones, mejor feedback visual)
- Integración del logo oficial de MONITA
- Documentación técnica (README, guías de instalación)
- Creación de scripts de inicio (run.bat, run.sh)
- Versionado (v2.0 Beta)

**Hito**: Sistema documentado y listo para uso

### Y.2.3. Tecnologías Utilizadas

- **Backend**: Python 3.8+, FastAPI 0.104.1, Uvicorn
- **Modelo de ML**: TensorFlow 2.13+, Keras
- **Procesamiento de datos**: NumPy, Pandas
- **Frontend**: HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.3
- **Base de datos**: Excel (openpyxl para lectura)
- **Validación**: Pydantic 2.0+

## Y.3. Arquitectura del Sistema

### Y.3.1. Arquitectura General

La aplicación sigue una arquitectura cliente-servidor de tres capas:

```
┌─────────────────────────────────────────────────────────────┐
│                    CAPA DE PRESENTACIÓN                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Frontend (HTML/CSS/JavaScript)                      │  │
│  │  - Interfaz de usuario                              │  │
│  │  - Validación en cliente                            │  │
│  │  - Comunicación con API                             │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/REST
┌─────────────────────────────────────────────────────────────┐
│                    CAPA DE APLICACIÓN                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Backend FastAPI (app.py)                            │  │
│  │  - Endpoints REST                                    │  │
│  │  - Validación de entrada                            │  │
│  │  - Lógica de negocio                                │  │
│  │  - Enriquecimiento de resultados                    │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    CAPA DE DATOS/MODELO                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Model Utils  │  │   Modelo     │  │ Base Datos   │     │
│  │ (model_utils)│  │  BiGRU+      │  │  Medidas     │     │
│  │              │  │  fastText    │  │  (Excel)     │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

### Y.3.2. Componentes Principales

#### Y.3.2.1. Backend (app.py)

El backend está implementado en `app.py` y utiliza FastAPI como framework web. Sus componentes principales son:

- **Aplicación FastAPI**: Configuración principal con metadatos (título, descripción, versión)
- **Modelos Pydantic**: 
  - `PredictionRequest`: Define la estructura de entrada (texto, threshold opcional, top_k opcional)
  - `PredictionResponse`: Define la estructura de salida (success, predictions, active_labels, message)
- **Variables globales**: Estado del modelo cargado y datos de medidas
- **Endpoints**:
  - `GET /`: Sirve la página HTML principal
  - `POST /api/predict`: Endpoint principal para predicciones
  - `GET /api/health`: Health check del sistema
  - `GET /api/info`: Información sobre el modelo y la aplicación

#### Y.3.2.2. Módulo de Modelo (model_utils.py)

El módulo `model_utils.py` encapsula toda la lógica relacionada con el modelo de deep learning:

- **Carga de artefactos**: Función `load_model_artifacts()` que carga:
  - Modelo Keras (.keras)
  - Tokenizer (pickle)
  - Umbrales optimizados (NumPy)
  - Nombres de etiquetas (JSON o inferidos)
- **Preprocesamiento**: Función `preprocess_text()` que:
  - Tokeniza el texto usando el tokenizer entrenado
  - Aplica padding/truncado a MAX_LEN (400 tokens)
- **Predicción**: Función `predict()` que:
  - Preprocesa el texto
  - Realiza la inferencia con el modelo
  - Aplica umbrales (por etiqueta o global)
  - Ordena resultados por probabilidad
  - Aplica top_k si se especifica

#### Y.3.2.3. Frontend

El frontend está compuesto por tres archivos principales:

- **templates/index.html**: Estructura HTML con:
  - Header con logo y descripción
  - Formulario de entrada con textarea
  - Controles opcionales (threshold, top_k)
  - Sección de resultados
  - Secciones de error y advertencia
- **static/style.css**: Estilos personalizados para:
  - Diseño responsive
  - Tarjetas de predicción con estados (activo/inactivo)
  - Badges de probabilidad con colores
  - Animaciones de entrada
- **static/app.js**: Lógica JavaScript para:
  - Contadores en tiempo real (caracteres/palabras)
  - Validación de formulario
  - Comunicación con API mediante fetch
  - Renderizado de resultados
  - Manejo de errores y advertencias

### Y.3.3. Flujo de Datos

El siguiente diagrama muestra el flujo de datos desde la entrada del usuario hasta la presentación de resultados:

```
Usuario
  │
  ├─► [Ingresa texto en interfaz web]
  │
  ▼
Frontend (app.js)
  │
  ├─► [Validación en cliente]
  ├─► [Contador caracteres/palabras]
  │
  ▼
HTTP POST /api/predict
  │
  ▼
Backend (app.py)
  │
  ├─► [Validación de entrada (Pydantic)]
  ├─► [Verificación modelo cargado]
  │
  ▼
model_utils.py
  │
  ├─► [Preprocesamiento: tokenización]
  ├─► [Padding/truncado a 400 tokens]
  │
  ▼
Modelo TensorFlow/Keras
  │
  ├─► [Inferencia: probabilidades]
  │
  ▼
model_utils.py
  │
  ├─► [Aplicación de umbrales]
  ├─► [Ordenamiento por probabilidad]
  ├─► [Aplicación de top_k si aplica]
  │
  ▼
Backend (app.py)
  │
  ├─► [Enriquecimiento con base de datos Excel]
  ├─► [Mapeo códigos → información medidas]
  │
  ▼
HTTP Response JSON
  │
  ▼
Frontend (app.js)
  │
  ├─► [Renderizado de resultados]
  ├─► [Diferenciación visual activo/inactivo]
  │
  ▼
Usuario
  │
  └─► [Visualiza resultados con información completa]
```

### Y.3.4. Integración con el Modelo

La integración con el modelo de deep learning se realiza mediante:

1. **Carga al inicio**: El modelo se carga una vez cuando la aplicación inicia (evento `startup` de FastAPI), no en cada petición, optimizando el rendimiento.

2. **Preprocesamiento consistente**: El texto se procesa exactamente igual que durante el entrenamiento:
   - Mismo tokenizer
   - Misma longitud máxima (400 tokens)
   - Mismo método de padding/truncado

3. **Umbrales optimizados**: Se utilizan los umbrales calculados durante la validación del modelo, uno por etiqueta, para maximizar el rendimiento.

4. **Manejo de memoria**: El modelo se mantiene en memoria global, permitiendo reutilización eficiente.

## Y.4. Descripción de la Interfaz de Usuario

### Y.4.1. Página Principal

La interfaz principal (captura de pantalla recomendada: `Figura Y.1 - Interfaz principal de MONITA`) presenta:

**Header**:
- Logo oficial de MONITA (centrado, altura máxima 120px)
- Título completo: "Modelo de Orientación basado en Narrativas para Inferencia de Tratamiento Ambiental"
- Subtítulo: "Predicción de Medidas de Mitigación Ambiental"
- Descripción breve del propósito de la herramienta
- Nota sobre validación experta requerida
- Badge de versión (v2.0 Beta)

**Sección de Entrada** (tarjeta con fondo azul):
- Título: "Ingrese la narrativa del proyecto"
- Textarea grande (8 filas) con placeholder descriptivo
- Botón "Limpiar" para borrar el texto rápidamente
- Contador en tiempo real: "X / 6000 caracteres | Y palabras"
- Advertencia visual cuando se acerca al límite (color amarillo/rojo)
- Campo opcional "Umbral de confianza" (0.0 - 1.0)
- Campo opcional "Mostrar top K etiquetas" (1 - 50)
- Botón principal "Predecir Medidas" con spinner de carga

**Sección de Resultados** (tarjeta con fondo verde, oculta inicialmente):
- Título: "Resultados de la Predicción"
- Alerta de resumen con número de medidas identificadas
- Lista de predicciones, cada una mostrando:
  - Código de medida (ej: ISH6027) en fuente monospace y color azul
  - Badge de probabilidad con color según nivel:
    - Verde: ≥ 70% (alta confianza)
    - Amarillo: 50-70% (confianza media)
    - Gris: < 50% (baja confianza)
  - Nombre completo de la medida
  - Tipo de impacto ambiental
  - Indicador visual (borde izquierdo verde) si supera el umbral
  - Mensaje si no supera el umbral

**Secciones de Mensajes**:
- Alerta de error (roja) para errores de validación o del servidor
- Alerta de advertencia (amarilla) para mensajes informativos

**Footer**:
- Nombre completo del proyecto
- Versión y nota sobre validación experta

### Y.4.2. Flujo de Interacción

1. **Estado inicial**: El usuario ve el formulario vacío y la sección de resultados oculta.

2. **Ingreso de texto**: Al escribir, el contador se actualiza en tiempo real. Si el texto es muy largo, aparece una advertencia visual.

3. **Configuración opcional**: El usuario puede ajustar el umbral de confianza o el número de top etiquetas, o dejar los valores por defecto.

4. **Envío**: Al hacer clic en "Predecir Medidas":
   - El botón muestra un spinner y se deshabilita
   - El texto del botón cambia a "Procesando..."
   - Se ocultan resultados y mensajes previos

5. **Procesamiento**: La aplicación muestra el indicador de carga mientras se procesa la petición.

6. **Resultados**: Una vez recibida la respuesta:
   - Se muestran los resultados en la tarjeta verde
   - Las medidas activas tienen borde izquierdo verde y fondo ligeramente verde
   - Las medidas inactivas tienen borde gris y opacidad reducida
   - La página hace scroll suave a los resultados
   - Si no hay medidas activas, se muestra un mensaje informativo

7. **Manejo de errores**: Si ocurre un error:
   - Se muestra una alerta roja con el mensaje de error
   - La página hace scroll a la alerta
   - El botón vuelve a su estado normal

### Y.4.3. Características de Usabilidad

- **Feedback visual inmediato**: Contadores en tiempo real, colores de advertencia, indicadores de carga
- **Validación proactiva**: Validación tanto en cliente como en servidor
- **Mensajes claros**: Errores y advertencias con mensajes descriptivos
- **Diseño responsive**: La interfaz se adapta a diferentes tamaños de pantalla
- **Accesibilidad**: Uso de Bootstrap que incluye características de accesibilidad
- **Navegación intuitiva**: Scroll automático a resultados/errores para mejor experiencia

## Y.5. Detalles Técnicos de Implementación

### Y.5.1. Manejo del Modelo

El modelo se carga mediante la función `load_model_artifacts()` que:

1. Busca los archivos del modelo en el directorio configurado (por defecto o mediante variable de entorno `MODEL_DIR`)
2. Carga el modelo Keras usando `tf.keras.models.load_model()`
3. Carga el tokenizer desde un archivo pickle
4. Carga los umbrales desde un archivo NumPy
5. Intenta cargar los nombres de etiquetas desde varios lugares posibles:
   - `label_names.json` en el directorio de la app
   - `label_names.json` en el directorio del modelo
   - `label_names.pkl` en el directorio del modelo
   - Inferidos desde archivos CSV de resultados de test

### Y.5.2. Enriquecimiento de Resultados

El enriquecimiento se realiza en la función `enrich_predictions_with_measure_info()`:

1. Se carga el Excel `MedidasAmbientales.xlsx` al inicio de la aplicación
2. Se crea un mapeo de códigos de etiqueta a información de medida:
   - Los códigos tienen formato PREFIX + IDMedida (ej: ISH6027)
   - Se crean mapeos para prefijos comunes: ISH, ISA, ISE, CDA, PAH
   - EXC9999 se maneja especialmente
3. Para cada predicción, se busca en el mapeo y se agrega la información
4. Si no se encuentra, se intenta extraer el IDMedida del código y se muestra información genérica

### Y.5.3. Validación y Manejo de Errores

**Validación en el cliente (JavaScript)**:
- Texto no vacío
- Longitud máxima de caracteres (6000)
- Validación de threshold (0.0 - 1.0) si se proporciona
- Validación de top_k (1 - 50) si se proporciona

**Validación en el servidor (FastAPI + Pydantic)**:
- Validación automática mediante modelos Pydantic
- Validación adicional de rangos y límites
- Mensajes de error descriptivos en español

**Manejo de errores**:
- Errores de validación: HTTP 400 con mensaje descriptivo
- Modelo no cargado: HTTP 503
- Errores internos: HTTP 500 con logging detallado
- Todos los errores se registran en logs para debugging

### Y.5.4. Optimizaciones

- **Carga única del modelo**: El modelo se carga al inicio, no en cada petición
- **Reutilización de tokenizer**: El tokenizer se mantiene en memoria
- **Carga única de Excel**: La base de datos de medidas se carga una vez al inicio
- **Predicción eficiente**: Uso de `model.predict()` con `verbose=0` para evitar output innecesario
- **Async/await**: FastAPI permite manejo asíncrono de peticiones (aunque la predicción del modelo es síncrona)

## Y.6. Configuración y Despliegue

### Y.6.1. Requisitos del Sistema

- Python 3.8 o superior
- TensorFlow 2.13 o superior
- Dependencias listadas en `requirements.txt`

### Y.6.2. Archivos del Modelo Requeridos

La aplicación requiere los siguientes archivos del modelo entrenado:
- `best_bigru_fasttext.keras` (o `final_bigru_fastText.keras`): Modelo Keras
- `tokenizer.pkl`: Tokenizer usado en el entrenamiento
- `thresholds_bigru_fasttext.npy`: Umbrales optimizados por etiqueta
- `label_names.json` (opcional): Nombres de etiquetas (se puede inferir)

### Y.6.3. Configuración

La ruta del modelo se puede configurar de dos formas:
1. Variable de entorno `MODEL_DIR`
2. Modificando `DEFAULT_MODEL_DIR` en `model_utils.py`

### Y.6.4. Inicio de la Aplicación

La aplicación se inicia con:
```bash
python app.py
```

O usando uvicorn directamente:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

Scripts de inicio están disponibles:
- `run.bat` (Windows)
- `run.sh` (Linux/Mac)

## Y.7. Resumen

Este capítulo ha presentado una descripción completa de la herramienta software MONITA, incluyendo:

- **Proceso de desarrollo**: Metodología iterativa con 5 fases claramente definidas
- **Arquitectura**: Sistema de tres capas (presentación, aplicación, datos/modelo) con componentes bien definidos
- **Flujo de datos**: Desde la entrada del usuario hasta la presentación de resultados
- **Interfaz de usuario**: Descripción detallada de la interfaz y el flujo de interacción
- **Detalles técnicos**: Implementación del manejo del modelo, enriquecimiento de resultados, validación y optimizaciones
- **Configuración**: Requisitos y procedimientos de despliegue

La herramienta está lista para uso y proporciona una interfaz completa y funcional para la predicción de medidas de mitigación ambiental a partir de narrativas de proyectos rurales.

