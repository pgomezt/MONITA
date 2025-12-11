# Capítulo X - Identificación de Requisitos

## X.1. Introducción

El desarrollo de la herramienta software MONITA (Modelo de Orientación basado en Narrativas para Inferencia de Tratamiento Ambiental) surge de la necesidad de automatizar y agilizar el proceso de identificación de medidas de mitigación ambiental en proyectos de desarrollo rural. Este capítulo presenta el trabajo previo realizado para guiar el desarrollo del software, incluyendo la identificación del problema, el contexto de uso y los requisitos funcionales y no funcionales identificados.

## X.2. Identificación del Problema

### X.2.1. Problema Principal

En el contexto de proyectos de desarrollo rural, especialmente aquellos que siguen metodologías como USAID MONITOR, existe la necesidad de identificar y asignar medidas de mitigación ambiental apropiadas a partir de descripciones textuales (narrativas) de sub-actividades de proyectos. Tradicionalmente, este proceso requiere:

1. **Revisión manual experta**: Especialistas en medio ambiente deben leer y analizar cada narrativa de proyecto para identificar las medidas de mitigación aplicables.

2. **Conocimiento especializado**: El proceso requiere conocimiento profundo tanto del dominio ambiental como de las categorías de medidas disponibles (identificadas mediante códigos como ISH6027, ISA6004, EXC9999, etc.).

3. **Tiempo considerable**: La revisión manual de cada narrativa puede tomar tiempo significativo, especialmente cuando se manejan grandes volúmenes de proyectos.

4. **Consistencia**: Diferentes evaluadores pueden tener interpretaciones ligeramente diferentes, afectando la consistencia en la asignación de medidas.

### X.2.2. Oportunidad de Automatización

La naturaleza textual de las narrativas y la existencia de un modelo de deep learning previamente entrenado (BiGRU + fastText ES) que realiza clasificación multi-etiqueta sobre estas narrativas, presenta una oportunidad clara para desarrollar una herramienta software que:

- Automatice el proceso de predicción de medidas de mitigación
- Proporcione resultados de forma inmediata
- Mantenga consistencia en las predicciones
- Facilite la validación experta posterior

## X.3. Contexto de Uso y Funcionamiento

### X.3.1. Usuarios Objetivo

La aplicación está dirigida a:

1. **Evaluadores ambientales**: Profesionales que necesitan identificar medidas de mitigación para proyectos rurales de forma rápida y eficiente.

2. **Gestores de proyectos**: Personal que requiere una herramienta de apoyo para la evaluación inicial de proyectos.

3. **Consultores ambientales**: Expertos que pueden usar la herramienta como punto de partida para sus evaluaciones.

### X.3.2. Escenario de Uso Típico

El flujo de uso típico de la aplicación es el siguiente:

1. **Entrada**: El usuario ingresa una descripción textual (narrativa) de una sub-actividad o proyecto rural en español.

2. **Procesamiento**: La aplicación:
   - Preprocesa el texto de forma consistente con el modelo entrenado
   - Realiza la inferencia utilizando el modelo de deep learning
   - Aplica umbrales optimizados por etiqueta para determinar qué medidas son activas
   - Enriquece los resultados con información adicional de una base de datos de medidas

3. **Salida**: El usuario recibe:
   - Lista de medidas de mitigación predichas con sus códigos (ej: ISH6027, ISA6004)
   - Probabilidades asociadas a cada medida
   - Información detallada de cada medida (nombre, impacto ambiental)
   - Indicación de qué medidas superan el umbral de confianza

4. **Validación**: El usuario (experto) valida los resultados y puede ajustar parámetros como umbral de confianza o número de top etiquetas a mostrar.

### X.3.3. Características del Dominio

- **Lenguaje**: Español (texto en UTF-8)
- **Tipo de texto**: Narrativas descriptivas de proyectos rurales, similares a las utilizadas en metodologías USAID MONITOR
- **Longitud típica**: Textos de hasta 400 tokens (aproximadamente 2000-2400 caracteres), aunque la aplicación acepta hasta 6000 caracteres con truncado automático
- **Salida**: Clasificación multi-etiqueta (múltiples medidas pueden aplicarse simultáneamente)
- **Códigos de medidas**: Formato PREFIX + IDMedida (ej: ISH6027, donde ISH es el prefijo y 6027 es el ID de la medida)

## X.4. Trabajo Previo y Fundamentación

### X.4.1. Modelo de Deep Learning Pre-existente

El desarrollo de la herramienta software se basa en un modelo de deep learning previamente entrenado que utiliza:

- **Arquitectura**: Transfer Learning con fastText ES (embeddings pre-entrenados en español) + Bidirectional GRU
- **Tarea**: Clasificación multi-etiqueta
- **Dataset de entrenamiento**: Narrativas de proyectos rurales con etiquetas de medidas de mitigación
- **Parámetros del modelo**:
  - MAX_LEN: 400 tokens
  - VOCAB_SIZE: 30,000
  - Embeddings: fastText ES (300 dimensiones)
  - GRU: Bidireccional con 128 unidades
  - Capa densa: 128 unidades con activación GELU
  - Dropout: 0.3
  - Salida: Sigmoid para multi-etiqueta

Este modelo fue entrenado y evaluado previamente, proporcionando métricas de rendimiento que justifican su uso en producción.

### X.4.2. Base de Datos de Medidas Ambientales

Existe una base de datos en formato Excel (`MedidasAmbientales.xlsx`) que contiene información estructurada sobre las medidas de mitigación:

- **IDMedida**: Identificador numérico de la medida
- **NombreMedida**: Nombre descriptivo completo de la medida
- **ImpactoMedida**: Tipo de impacto ambiental que la medida mitiga

Esta base de datos permite enriquecer las predicciones del modelo con información contextual útil para el usuario.

### X.4.3. Umbrales Optimizados

Durante el entrenamiento y validación del modelo, se calcularon umbrales optimizados por etiqueta que maximizan el rendimiento (típicamente balanceando precisión y recall). Estos umbrales están almacenados en un archivo NumPy y se utilizan por defecto en la aplicación.

## X.5. Requisitos Funcionales

Basándose en el análisis del problema y el contexto de uso, se identificaron los siguientes requisitos funcionales:

### RF1. Predicción de Medidas de Mitigación
**Descripción**: El sistema debe ser capaz de recibir una narrativa textual en español y devolver una lista de medidas de mitigación ambiental predichas con sus probabilidades asociadas.

**Prioridad**: Alta

**Criterios de aceptación**:
- El sistema acepta texto en español de hasta 6000 caracteres
- El sistema procesa el texto de forma consistente con el modelo entrenado
- El sistema devuelve predicciones con probabilidades entre 0 y 1
- El sistema identifica qué medidas superan el umbral de confianza

### RF2. Enriquecimiento de Resultados
**Descripción**: El sistema debe enriquecer las predicciones con información adicional de la base de datos de medidas (nombre completo, impacto ambiental).

**Prioridad**: Alta

**Criterios de aceptación**:
- Cada medida predicha incluye su código (ej: ISH6027)
- Cada medida incluye su nombre completo
- Cada medida incluye el tipo de impacto que mitiga
- Si una medida no está en la base de datos, se muestra información genérica

### RF3. Configuración de Umbrales
**Descripción**: El sistema debe permitir al usuario configurar el umbral de confianza para las predicciones, ya sea usando umbrales optimizados por etiqueta (por defecto) o un umbral global personalizado.

**Prioridad**: Media

**Criterios de aceptación**:
- Por defecto, se usan umbrales optimizados por etiqueta
- El usuario puede especificar un umbral global entre 0.0 y 1.0
- El sistema valida que el umbral esté en el rango válido

### RF4. Visualización de Resultados
**Descripción**: El sistema debe presentar los resultados de forma clara y organizada, diferenciando visualmente las medidas que superan el umbral de las que no.

**Prioridad**: Alta

**Criterios de aceptación**:
- Los resultados se muestran ordenados por probabilidad descendente
- Las medidas activas (que superan el umbral) se distinguen visualmente
- Se muestra la probabilidad en formato porcentual
- Se muestra información completa de cada medida

### RF5. Validación de Entrada
**Descripción**: El sistema debe validar la entrada del usuario y proporcionar mensajes de error claros cuando la entrada no sea válida.

**Prioridad**: Alta

**Criterios de aceptación**:
- El sistema rechaza texto vacío
- El sistema rechaza texto que exceda 6000 caracteres
- El sistema valida que los parámetros opcionales (threshold, top_k) estén en rangos válidos
- Los mensajes de error son claros y orientan al usuario

### RF6. Interfaz Web Intuitiva
**Descripción**: El sistema debe proporcionar una interfaz web que sea fácil de usar, con contadores de caracteres/palabras en tiempo real y feedback visual durante el procesamiento.

**Prioridad**: Media

**Criterios de aceptación**:
- La interfaz muestra contador de caracteres y palabras en tiempo real
- La interfaz muestra un indicador de carga durante el procesamiento
- La interfaz es responsive (funciona en diferentes tamaños de pantalla)
- La interfaz incluye un botón para limpiar el texto de entrada

## X.6. Requisitos No Funcionales

### RNF1. Rendimiento
**Descripción**: El sistema debe procesar las predicciones en un tiempo razonable.

**Criterios**:
- Tiempo de respuesta típico: < 2 segundos para textos normales
- El modelo se carga una vez al inicio de la aplicación (no en cada petición)

### RNF2. Disponibilidad
**Descripción**: El sistema debe estar disponible para su uso una vez iniciado.

**Criterios**:
- El sistema verifica que el modelo esté cargado antes de aceptar peticiones
- El sistema proporciona un endpoint de health check

### RNF3. Mantenibilidad
**Descripción**: El código debe ser modular, bien documentado y fácil de mantener.

**Criterios**:
- Separación clara entre backend (FastAPI) y frontend (HTML/CSS/JS)
- Utilidades del modelo en módulo separado (`model_utils.py`)
- Código documentado con docstrings
- Logging adecuado para debugging

### RNF4. Escalabilidad
**Descripción**: El sistema debe poder manejar múltiples peticiones concurrentes.

**Criterios**:
- Uso de FastAPI que soporta async/await
- El modelo se carga una vez y se reutiliza para todas las peticiones

### RNF5. Usabilidad
**Descripción**: La interfaz debe ser intuitiva y proporcionar feedback claro al usuario.

**Criterios**:
- Diseño limpio y moderno usando Bootstrap
- Mensajes de error y advertencia claros
- Indicadores visuales de estado (carga, éxito, error)

## X.7. Participación de Expertos en el Dominio

Aunque la herramienta software se desarrolla sobre un modelo previamente entrenado y validado, es importante destacar que:

1. **Validación experta requerida**: La aplicación incluye explícitamente la nota de que "Los resultados son indicativos y requieren validación experta", reconociendo que la herramienta es un apoyo, no un reemplazo del juicio experto.

2. **Umbrales optimizados**: Los umbrales utilizados por defecto fueron optimizados durante el entrenamiento del modelo, proceso que típicamente involucra validación con expertos en el dominio.

3. **Base de datos de medidas**: La base de datos `MedidasAmbientales.xlsx` que enriquece los resultados fue creada y validada por expertos en medidas de mitigación ambiental.

4. **Contexto de uso real**: El diseño de la aplicación considera el contexto real de uso en proyectos de desarrollo rural, donde los usuarios finales son típicamente evaluadores ambientales con conocimiento del dominio.

## X.8. Resumen

Este capítulo ha presentado la identificación de requisitos para la herramienta software MONITA, incluyendo:

- La identificación del problema: necesidad de automatizar la identificación de medidas de mitigación ambiental en proyectos rurales
- El contexto de uso: evaluadores ambientales que trabajan con narrativas de proyectos
- El trabajo previo: modelo de deep learning pre-entrenado, base de datos de medidas, y umbrales optimizados
- Requisitos funcionales: predicción, enriquecimiento, configuración, visualización, validación e interfaz
- Requisitos no funcionales: rendimiento, disponibilidad, mantenibilidad, escalabilidad y usabilidad
- Reconocimiento de la necesidad de validación experta

Estos requisitos guiaron el desarrollo de la herramienta software que se describe en el siguiente capítulo.

