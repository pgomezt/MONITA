# Guía Rápida de Inicio

## Inicio Rápido (3 pasos)

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Verificar archivos del modelo

Asegúrate de que los siguientes archivos existan en el directorio del modelo:
- `best_bigru_fasttext.keras` (o `final_bigru_fastText.keras`)
- `tokenizer.pkl`
- `thresholds_bigru_fasttext.npy`

Por defecto, la aplicación busca en:
```
C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\OutputModelos\run_20251112_115859
```

Si tus archivos están en otra ubicación, edita `model_utils.py` o establece la variable de entorno:
```bash
set MODEL_DIR=ruta\a\tu\directorio
```

### 3. Iniciar la aplicación

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

**O manualmente:**
```bash
python app.py
```

### 4. Acceder a la aplicación

Abre tu navegador en: **http://localhost:8000**

## Estructura de Archivos

```
App/
├── app.py                    # Backend FastAPI
├── model_utils.py            # Utilidades del modelo
├── label_names.json          # Nombres de etiquetas (generado automáticamente)
├── requirements.txt          # Dependencias
├── README.md                 # Documentación completa
├── QUICKSTART.md            # Esta guía
├── run.bat / run.sh          # Scripts de inicio
├── templates/
│   └── index.html           # Frontend
├── static/
│   ├── style.css           # Estilos
│   └── app.js              # JavaScript
└── MedidasAmbientales.xlsx  # Base de datos de medidas
```

## Solución Rápida de Problemas

### Error: "El modelo no está cargado"
- Verifica que los archivos del modelo existan en la ruta correcta
- Revisa los logs del servidor para ver errores específicos

### Error: "No se encontró el tokenizer"
- Asegúrate de que `tokenizer.pkl` esté en el directorio del modelo
- Verifica que el archivo no esté corrupto

### Error: "No se muestran descripciones"
- Verifica que `MedidasAmbientales.xlsx` esté en el directorio `App/`
- Asegúrate de que el Excel tenga las columnas: `IDMedida`, `NombreMedida`, `ImpactoMedida`

### Puerto 8000 ya en uso
```bash
# Cambiar el puerto en app.py o usar:
uvicorn app:app --port 8001
```

## Uso de la API

### Endpoint principal
```bash
POST http://localhost:8000/api/predict
Content-Type: application/json

{
  "text": "Descripción del proyecto...",
  "threshold": 0.5,  # opcional
  "top_k": 10        # opcional
}
```

### Documentación interactiva
Visita: http://localhost:8000/docs

## Características

✅ Interfaz web completa y moderna  
✅ Predicción multi-etiqueta con umbrales optimizados  
✅ Información detallada de cada medida  
✅ Validación de entrada y manejo de errores  
✅ Contador de caracteres/palabras en tiempo real  
✅ Diseño responsive  

## Notas

- El modelo fue entrenado con `MAX_LEN=400` tokens
- Los umbrales por defecto son optimizados por etiqueta
- Los resultados requieren validación experta
- El texto debe estar en español (UTF-8)




