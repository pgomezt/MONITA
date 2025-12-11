# MONITA - Aplicación Web v2.0 (Beta)

**MONITA: Modelo de Orientación basado en Narrativas para Inferencia de Tratamiento Ambiental**

Aplicación web completa (backend + frontend) para predecir medidas de mitigación ambiental a partir de narrativas de proyectos rurales, utilizando un modelo de deep learning basado en **Transfer Learning: fastText ES + Bidirectional GRU**.

## Descripción

Esta herramienta toma descripciones textuales (en español) de sub-actividades de proyectos de desarrollo rural y predice códigos de medidas de mitigación ambiental mediante clasificación multi-etiqueta.

### Modelo Utilizado

- **Modelo**: Transfer Learning: fastText ES + Bidirectional GRU
- **Tarea**: Clasificación multi-etiqueta
- **Dominio**: Narrativas de proyectos rurales (tipo USAID MONITOR)
- **Salida**: Códigos de medidas de mitigación (ej: EXC9999, ISH6027, etc.)

## Estructura del Proyecto

```
App/
├── app.py                 # Backend FastAPI
├── model_utils.py         # Utilidades para cargar y usar el modelo
├── requirements.txt       # Dependencias Python
├── README.md             # Este archivo
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   ├── style.css         # Estilos CSS
│   └── app.js            # JavaScript del frontend
└── MedidasAmbientales.xlsx  # Base de datos de medidas (IDMedida, NombreMedida, ImpactoMedida)
```

## Requisitos

- Python 3.8 o superior
- TensorFlow 2.13 o superior
- Los archivos del modelo entrenado:
  - `best_bigru_fasttext.keras` (o `final_bigru_fastText.keras`)
  - `tokenizer.pkl`
  - `thresholds_bigru_fasttext.npy`
  - `label_names` (se infiere automáticamente desde los resultados de test)

## Instalación

1. **Clonar o descargar el proyecto**

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Configurar rutas del modelo**:

   Por defecto, la aplicación busca los archivos del modelo en:
   ```
   C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\OutputModelos\run_20251112_115859
   ```

   Si tus archivos están en otra ubicación, puedes:
   - Modificar la variable `DEFAULT_MODEL_DIR` en `model_utils.py`, o
   - Establecer la variable de entorno `MODEL_DIR` antes de ejecutar:
     ```bash
     set MODEL_DIR=ruta\a\tu\directorio\del\modelo
     python app.py
     ```

4. **Verificar que el Excel de medidas esté en el directorio**:
   - El archivo `MedidasAmbientales.xlsx` debe estar en el mismo directorio que `app.py`
   - Debe contener las columnas: `IDMedida`, `NombreMedida`, `ImpactoMedida`

## Uso

### Iniciar el servidor

```bash
python app.py
```

O usando uvicorn directamente:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

### Acceder a la aplicación

- **Interfaz web**: http://localhost:8000
- **Documentación API**: http://localhost:8000/docs
- **Health check**: http://localhost:8000/api/health

### Uso de la API

**Endpoint principal**: `POST /api/predict`

**Request body**:
```json
{
  "text": "Descripción del proyecto rural...",
  "threshold": 0.5,  // opcional, por defecto usa umbrales por etiqueta
  "top_k": 10        // opcional, número de top etiquetas a devolver
}
```

**Response**:
```json
{
  "success": true,
  "predictions": [
    {
      "label": "ISH6027",
      "probability": 0.85,
      "is_active": true,
      "measure_info": {
        "IDMedida": "6027",
        "NombreMedida": "Dotar y utilizar equipos de protección...",
        "ImpactoMedida": "Impactos en la salud humana"
      }
    }
  ],
  "active_labels": ["ISH6027", "ISA6004"],
  "message": null
}
```

## Características

### Backend (FastAPI)

- ✅ Carga automática del modelo, tokenizer y umbrales al iniciar
- ✅ Preprocesamiento de texto consistente con el entrenamiento
- ✅ Predicción multi-etiqueta con umbrales optimizados por etiqueta
- ✅ Enriquecimiento de resultados con información del Excel
- ✅ Manejo robusto de errores
- ✅ Validación de entrada (longitud, formato)
- ✅ Documentación automática con Swagger/OpenAPI

### Frontend (HTML/CSS/JS)

- ✅ Interfaz limpia y minimalista con Bootstrap
- ✅ Contador de caracteres y palabras en tiempo real
- ✅ Validación de entrada en el cliente
- ✅ Indicador de carga durante el procesamiento
- ✅ Visualización clara de resultados con:
  - Códigos de medidas predichos
  - Probabilidades en porcentaje
  - Nombres y descripciones de medidas
  - Impactos asociados
- ✅ Mensajes informativos cuando no hay predicciones
- ✅ Diseño responsive

### Funcionalidades Adicionales

- **Umbrales configurables**: Usa umbrales optimizados por etiqueta (por defecto) o un umbral global
- **Top-K**: Opción para mostrar siempre las top-K etiquetas aunque no superen el umbral
- **Mapeo de códigos**: Los códigos de etiqueta (ej: ISH6027) se mapean automáticamente a la información del Excel
- **Control de longitud**: Validación y advertencias para textos muy largos

## Configuración del Modelo

El modelo fue entrenado con los siguientes parámetros (según el notebook):

- **MAX_LEN**: 400 tokens
- **VOCAB_SIZE**: 30000
- **Arquitectura**: 
  - Embedding con fastText ES (300 dimensiones)
  - Bidirectional GRU (128 unidades)
  - Dense layer (128 unidades, activación GELU)
  - Dropout (0.3)
  - Dense output (sigmoid, multi-etiqueta)

## Notas Importantes

1. **Validación experta requerida**: Los resultados son indicativos y deben ser validados por expertos en el dominio.

2. **Preprocesamiento**: El texto se procesa con el mismo tokenizer usado en el entrenamiento. No se aplica limpieza adicional (lowercase, etc.) a menos que se haya hecho durante el entrenamiento.

3. **Longitud de entrada**: El modelo acepta hasta 400 tokens. Textos más largos se truncan automáticamente.

4. **Umbrales**: Por defecto, se usan umbrales optimizados por etiqueta (calculados en validación). Puedes usar un umbral global si lo prefieres.

5. **Encoding**: El modelo espera texto en español con encoding UTF-8.

## Solución de Problemas

### El modelo no carga

- Verifica que los archivos del modelo estén en la ruta correcta
- Revisa los logs del servidor para ver errores específicos
- Asegúrate de que TensorFlow esté instalado correctamente

### Error al cargar el tokenizer

- Verifica que `tokenizer.pkl` exista y no esté corrupto
- Asegúrate de usar el mismo tokenizer que se usó en el entrenamiento

### No se muestran descripciones de medidas

- Verifica que `MedidasAmbientales.xlsx` esté en el directorio correcto
- Asegúrate de que el Excel tenga las columnas: `IDMedida`, `NombreMedida`, `ImpactoMedida`
- Los códigos de etiqueta deben tener formato: `PREFIX + IDMedida` (ej: ISH6027 → IDMedida 6027)

### Error de memoria

- Si tienes problemas de memoria, reduce el batch_size en las predicciones (actualmente es 1)
- Considera usar una GPU si está disponible

## Desarrollo

### Estructura de Código

- `app.py`: Servidor FastAPI con endpoints y lógica de negocio
- `model_utils.py`: Funciones para cargar modelo, preprocesar texto y predecir
- `templates/index.html`: Interfaz de usuario
- `static/style.css`: Estilos personalizados
- `static/app.js`: Lógica del frontend y comunicación con la API

### Extensión

Para agregar nuevas funcionalidades:

1. **Nuevos endpoints**: Agregar en `app.py`
2. **Nuevas utilidades del modelo**: Agregar en `model_utils.py`
3. **Cambios en UI**: Modificar `templates/index.html` y `static/app.js`

## Licencia

Este proyecto es parte de un Trabajo de Fin de Máster (TFM) y está destinado a uso académico.

## Contacto

Para preguntas o problemas, consulta la documentación del modelo en el notebook original o contacta al autor del TFM.

---

**Versión**: 2.0.0 (Beta)  
**Última actualización**: Noviembre 2025  
**Proyecto**: MONITA - Modelo de Orientación basado en Narrativas para Inferencia de Tratamiento Ambiental

