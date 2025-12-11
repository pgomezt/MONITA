# Diagramas y Guía de Capturas de Pantalla

Este documento contiene diagramas en formato Mermaid que pueden ser incluidos en el documento del TFM, así como una guía de las capturas de pantalla recomendadas.

## Diagramas en Formato Mermaid

### Diagrama 1: Arquitectura General del Sistema

```mermaid
graph TB
    subgraph "Capa de Presentación"
        UI[Interfaz Web<br/>HTML/CSS/JavaScript]
    end
    
    subgraph "Capa de Aplicación"
        API[Backend FastAPI<br/>app.py]
        VAL[Validación<br/>Pydantic]
        ENR[Enriquecimiento<br/>Resultados]
    end
    
    subgraph "Capa de Datos/Modelo"
        MU[Model Utils<br/>model_utils.py]
        ML[Modelo BiGRU<br/>+ fastText ES]
        DB[(Base de Datos<br/>Medidas.xlsx)]
    end
    
    UI -->|HTTP POST| API
    API --> VAL
    VAL --> MU
    MU --> ML
    ML --> MU
    MU --> API
    API --> ENR
    ENR --> DB
    ENR --> UI
```

### Diagrama 2: Flujo de Procesamiento de una Petición

```mermaid
sequenceDiagram
    participant U as Usuario
    participant F as Frontend
    participant B as Backend
    participant M as Model Utils
    participant ML as Modelo ML
    participant DB as Base Datos
    
    U->>F: Ingresa texto narrativa
    F->>F: Validación cliente
    F->>B: POST /api/predict
    B->>B: Validación Pydantic
    B->>M: preprocess_text()
    M->>M: Tokenización
    M->>M: Padding/Truncado
    M->>ML: predict()
    ML->>ML: Inferencia
    ML->>M: Probabilidades
    M->>M: Aplicar umbrales
    M->>M: Ordenar resultados
    M->>B: Predictions
    B->>DB: Buscar info medidas
    DB->>B: Info medidas
    B->>B: Enriquecer resultados
    B->>F: JSON Response
    F->>F: Renderizar resultados
    F->>U: Mostrar predicciones
```

### Diagrama 3: Estructura de Componentes del Backend

```mermaid
graph LR
    subgraph "app.py"
        APP[FastAPI App]
        EP1[GET /]
        EP2[POST /api/predict]
        EP3[GET /api/health]
        EP4[GET /api/info]
        REQ[PredictionRequest]
        RESP[PredictionResponse]
        LOAD[load_measures_data]
        ENRICH[enrich_predictions]
    end
    
    subgraph "model_utils.py"
        LOAD_M[load_model_artifacts]
        PREP[preprocess_text]
        PRED[predict]
        INFO[get_model_info]
    end
    
    APP --> EP1
    APP --> EP2
    APP --> EP3
    APP --> EP4
    EP2 --> REQ
    EP2 --> RESP
    EP2 --> LOAD
    EP2 --> ENRICH
    EP2 --> PRED
    PRED --> PREP
    PREP --> LOAD_M
    EP3 --> INFO
    EP4 --> INFO
```

### Diagrama 4: Flujo de Carga del Modelo al Inicio

```mermaid
flowchart TD
    START[Inicio aplicación] --> STARTUP[Evento startup FastAPI]
    STARTUP --> LOAD_EXCEL[Cargar MedidasAmbientales.xlsx]
    LOAD_EXCEL --> CREATE_MAP[Crear mapeo códigos → info]
    CREATE_MAP --> LOAD_MODEL[Cargar modelo .keras]
    LOAD_MODEL --> LOAD_TOKEN[Cargar tokenizer.pkl]
    LOAD_TOKEN --> LOAD_THRES[Cargar thresholds.npy]
    LOAD_THRES --> LOAD_LABELS[Cargar label_names]
    LOAD_LABELS --> CHECK{¿Labels<br/>encontrados?}
    CHECK -->|No| INFER[Inferir desde CSV]
    CHECK -->|Sí| READY[Modelo listo]
    INFER --> SAVE[Guardar label_names.json]
    SAVE --> READY
    READY --> SERVE[Servidor listo para peticiones]
```

### Diagrama 5: Proceso de Enriquecimiento de Resultados

```mermaid
flowchart TD
    PRED[Predicciones del modelo] --> LOOP[Para cada predicción]
    LOOP --> GET_CODE[Obtener código etiqueta<br/>ej: ISH6027]
    GET_CODE --> CHECK_MAP{¿Existe en<br/>mapeo?}
    CHECK_MAP -->|Sí| GET_INFO[Obtener info medida]
    CHECK_MAP -->|No| EXTRACT[Extraer IDMedida<br/>del código]
    EXTRACT --> CREATE_GEN[Crear info genérica]
    GET_INFO --> ADD[Agregar measure_info]
    CREATE_GEN --> ADD
    ADD --> MORE{¿Más<br/>predicciones?}
    MORE -->|Sí| LOOP
    MORE -->|No| RETURN[Retornar predicciones<br/>enriquecidas]
```

## Guía de Capturas de Pantalla Recomendadas

### Captura 1: Interfaz Principal (Estado Inicial)
**Descripción**: Captura de la página principal cuando se carga por primera vez, mostrando:
- Logo de MONITA
- Título y descripción del proyecto
- Formulario vacío con textarea
- Campos opcionales (threshold, top_k) vacíos
- Botón "Predecir Medidas" habilitado
- Sección de resultados oculta

**Uso sugerido**: Figura Y.1 - Interfaz principal de MONITA en estado inicial

### Captura 2: Interfaz con Texto Ingresado
**Descripción**: Captura mostrando:
- Textarea con una narrativa de ejemplo (texto en español sobre un proyecto rural)
- Contador de caracteres y palabras actualizado (ej: "1250 / 6000 caracteres | 180 palabras")
- Campos opcionales visibles pero sin modificar
- Botón listo para enviar

**Uso sugerido**: Figura Y.2 - Interfaz con narrativa ingresada

### Captura 3: Estado de Procesamiento
**Descripción**: Captura durante el procesamiento, mostrando:
- El botón "Predecir Medidas" con spinner visible
- Texto del botón cambiado a "Procesando..."
- Botón deshabilitado
- Resto de la interfaz visible pero sin resultados aún

**Uso sugerido**: Figura Y.3 - Estado de procesamiento de la predicción

### Captura 4: Resultados con Medidas Activas
**Descripción**: Captura mostrando resultados exitosos:
- Tarjeta de resultados visible (fondo verde)
- Alerta de resumen: "X medida(s) de mitigación identificada(s)"
- Lista de predicciones con:
  - Códigos de medida (ej: ISH6027, ISA6004) destacados
  - Badges de probabilidad con colores (verde para alta, amarillo para media)
  - Nombres completos de medidas
  - Tipos de impacto ambiental
  - Bordes verdes en medidas activas
- Al menos 3-4 medidas visibles para mostrar variedad

**Uso sugerido**: Figura Y.4 - Resultados de predicción con medidas identificadas

### Captura 5: Resultados con Medidas Inactivas
**Descripción**: Captura mostrando:
- Resultados donde algunas medidas no superan el umbral
- Medidas activas con borde verde y fondo ligeramente verde
- Medidas inactivas con borde gris, opacidad reducida, y mensaje "Esta medida no supera el umbral de confianza configurado"
- Diferencia visual clara entre activas e inactivas

**Uso sugerido**: Figura Y.5 - Diferenciación visual entre medidas activas e inactivas

### Captura 6: Mensaje Sin Resultados
**Descripción**: Captura mostrando:
- Resultados con mensaje informativo: "Para este texto, el modelo no encontró medidas de mitigación con confianza suficiente"
- Top 10 predicciones mostradas para referencia (aunque no superen el umbral)
- Mensaje orientando al usuario a reformular o proporcionar más detalles

**Uso sugerido**: Figura Y.6 - Mensaje informativo cuando no hay medidas activas

### Captura 7: Manejo de Errores
**Descripción**: Captura mostrando:
- Alerta de error (fondo rojo) visible
- Mensaje de error descriptivo (ej: "El texto es demasiado largo (6500 caracteres). El máximo permitido es 6000 caracteres")
- Formulario visible pero con el error destacado
- Scroll automático a la alerta de error

**Uso sugerido**: Figura Y.7 - Manejo de errores de validación

### Captura 8: Advertencia de Límite
**Descripción**: Captura mostrando:
- Textarea con texto cercano al límite (ej: 5800 caracteres)
- Contador en color amarillo o rojo según proximidad al límite
- Mensaje de advertencia visible: "⚠️ Cerca del límite" o "⚠️ Excede el límite"

**Uso sugerido**: Figura Y.8 - Sistema de advertencias visuales

### Captura 9: Documentación API (Swagger)
**Descripción**: Captura de la documentación interactiva de FastAPI en `/docs`, mostrando:
- Endpoints disponibles
- Esquemas de request/response
- Botón "Try it out" para probar la API
- Ejemplo de request JSON

**Uso sugerido**: Figura Y.9 - Documentación interactiva de la API (opcional, para capítulo técnico)

### Captura 10: Interfaz Responsive (Móvil)
**Descripción**: Captura de la interfaz en un dispositivo móvil o ventana estrecha, mostrando:
- Diseño adaptado a pantalla pequeña
- Elementos apilados verticalmente
- Textarea y botones con tamaño apropiado
- Resultados legibles

**Uso sugerido**: Figura Y.10 - Diseño responsive de la interfaz (opcional)

## Notas para las Capturas

1. **Resolución recomendada**: Al menos 1920x1080 para capturas de escritorio, o usar herramientas de captura de alta calidad
2. **Formato**: PNG o JPG de alta calidad
3. **Anonimización**: Si las narrativas de ejemplo contienen información sensible, usar datos ficticios pero realistas
4. **Consistencia**: Usar el mismo texto de ejemplo en múltiples capturas para mostrar el flujo completo
5. **Marcado opcional**: Se pueden agregar flechas o anotaciones para destacar elementos específicos si es necesario

## Ejemplo de Narrativa para Capturas

Para las capturas de ejemplo, se puede usar una narrativa ficticia pero realista como:

```
"El proyecto consiste en la construcción de una carretera de acceso de 15 kilómetros 
que conectará la comunidad rural de San Juan con la carretera principal. La obra 
incluirá la excavación de terreno, movimiento de tierra, construcción de puentes 
pequeños sobre dos quebradas, y la instalación de sistemas de drenaje. Durante la 
construcción se generará polvo, ruido por maquinaria pesada, y se afectará la 
vegetación local. Se prevé el uso de maquinaria pesada incluyendo excavadoras, 
volquetes y compactadoras. El proyecto contempla la reforestación de áreas afectadas 
al finalizar la construcción."
```

Esta narrativa es lo suficientemente detallada para generar predicciones interesantes y es representativa del tipo de texto que usarían los usuarios reales.

