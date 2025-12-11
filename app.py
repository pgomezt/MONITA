"""
Aplicación web FastAPI para predicción de medidas de mitigación ambiental.
"""
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, Field
from typing import Optional
import logging
import traceback
from pathlib import Path
import pandas as pd
import os

from model_utils import load_model_artifacts, predict, get_model_info, MAX_LEN

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(
    title="MONITA - Predicción de Medidas de Mitigación Ambiental",
    description="MONITA: Modelo de Orientación basado en Narrativas para Inferencia de Tratamiento Ambiental. API para predecir medidas de mitigación ambiental a partir de narrativas de proyectos rurales",
    version="2.0.0-beta"
)

# Modelos Pydantic para requests/responses
class PredictionRequest(BaseModel):
    text: str = Field(..., description="Texto descriptivo de la sub-actividad/proyecto rural", min_length=1)
    threshold: Optional[float] = Field(default=None, description="Umbral global para predicciones (opcional, por defecto usa umbrales por etiqueta)")
    top_k: Optional[int] = Field(default=None, description="Número de top etiquetas a devolver (opcional)")

class PredictionResponse(BaseModel):
    success: bool
    predictions: Optional[list] = None
    active_labels: Optional[list] = None
    message: Optional[str] = None
    error: Optional[str] = None

# Variables globales
_model_loaded = False
_measures_df = None
_label_to_measure = None

# Ruta al Excel de medidas
EXCEL_PATH = os.path.join(os.path.dirname(__file__), "MedidasAmbientales.xlsx")


def load_measures_data():
    """Carga el Excel con información de las medidas."""
    global _measures_df, _label_to_measure
    
    try:
        if os.path.exists(EXCEL_PATH):
            _measures_df = pd.read_excel(EXCEL_PATH)
            logger.info(f"Excel cargado: {len(_measures_df)} medidas")
            
            # Crear mapeo de códigos de etiqueta a información de medida
            # Los códigos tienen formato: PREFIX + IDMedida (ej: ISH5993, ISA6002, EXC9999)
            _label_to_measure = {}
            
            for _, row in _measures_df.iterrows():
                id_medida = str(row['IDMedida'])
                nombre = row['NombreMedida']
                impacto = row['ImpactoMedida']
                
                # Crear posibles códigos de etiqueta (prefijos comunes del dataset)
                # Basado en los códigos vistos: ISH, ISA, ISE, CDA, PAH, EXC
                prefixes = ['ISH', 'ISA', 'ISE', 'CDA', 'PAH']
                
                for prefix in prefixes:
                    label_code = f"{prefix}{id_medida}"
                    _label_to_measure[label_code] = {
                        'IDMedida': id_medida,
                        'NombreMedida': nombre,
                        'ImpactoMedida': impacto
                    }
                
                # EXC9999 es especial (puede tener IDMedida 9999 o no estar en el Excel)
                if id_medida == '9999' or id_medida == 9999:
                    _label_to_measure['EXC9999'] = {
                        'IDMedida': '9999',
                        'NombreMedida': nombre if pd.notna(nombre) else 'Medida especial',
                        'ImpactoMedida': impacto if pd.notna(impacto) else 'N/A'
                    }
            
            logger.info(f"Mapeo creado: {len(_label_to_measure)} códigos mapeados")
        else:
            logger.warning(f"No se encontró el Excel en: {EXCEL_PATH}")
            _measures_df = None
            _label_to_measure = {}
    except Exception as e:
        logger.error(f"Error cargando Excel: {e}")
        _measures_df = None
        _label_to_measure = {}


def enrich_predictions_with_measure_info(predictions):
    """Enriquece las predicciones con información del Excel."""
    enriched = []
    for pred in predictions:
        label = pred['label']
        enriched_pred = pred.copy()
        
        if _label_to_measure and label in _label_to_measure:
            measure_info = _label_to_measure[label]
            enriched_pred['measure_info'] = measure_info
        else:
            # Si no hay mapeo, intentar extraer IDMedida del código
            # Formato: PREFIX + IDMedida
            import re
            match = re.search(r'(\d+)$', label)
            if match:
                id_medida = match.group(1)
                enriched_pred['measure_info'] = {
                    'IDMedida': id_medida,
                    'NombreMedida': f'Medida {label}',
                    'ImpactoMedida': 'Información no disponible'
                }
            else:
                enriched_pred['measure_info'] = {
                    'IDMedida': 'N/A',
                    'NombreMedida': f'Medida {label}',
                    'ImpactoMedida': 'Información no disponible'
                }
        
        enriched.append(enriched_pred)
    
    return enriched


@app.on_event("startup")
async def startup_event():
    """Carga el modelo y datos al iniciar la aplicación."""
    global _model_loaded
    
    try:
        logger.info("Iniciando aplicación...")
        
        # Cargar datos de medidas
        load_measures_data()
        
        # Cargar modelo
        logger.info("Cargando modelo, tokenizer y umbrales...")
        model_dir = os.getenv("MODEL_DIR", "/app/modelo")
        
        load_model_artifacts(model_dir=model_dir)
        _model_loaded = True
        
        logger.info("✅ Modelo cargado correctamente")
        logger.info(f"Info del modelo: {get_model_info()}")
        
    except Exception as e:
        logger.error(f"❌ Error cargando modelo: {e}")
        logger.error(traceback.format_exc())
        _model_loaded = False


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Sirve la página principal."""
    html_path = Path(__file__).parent / "templates" / "index.html"
    if html_path.exists():
        with open(html_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    else:
        return HTMLResponse(content="""
        <html>
            <head><title>Predicción de Medidas Ambientales</title></head>
            <body>
                <h1>API de Predicción de Medidas Ambientales</h1>
                <p>La aplicación está funcionando. Accede a <a href="/docs">/docs</a> para la documentación de la API.</p>
                <p>Nota: El archivo templates/index.html no se encontró.</p>
            </body>
        </html>
        """)


@app.post("/api/predict", response_model=PredictionResponse)
async def predict_measures(request: PredictionRequest):
    """
    Endpoint principal para predecir medidas de mitigación ambiental.
    
    Recibe un texto descriptivo y devuelve las medidas predichas con sus probabilidades.
    """
    logger.info(f"Recibida solicitud de predicción. Texto length: {len(request.text)}, threshold: {request.threshold}, top_k: {request.top_k}")
    
    if not _model_loaded:
        raise HTTPException(
            status_code=503,
            detail="El modelo no está cargado. Por favor, verifica los logs del servidor."
        )
    
    # Validar texto
    text = request.text.strip()
    if not text:
        raise HTTPException(
            status_code=400,
            detail="El texto no puede estar vacío."
        )
    
    # Validar threshold si se proporciona
    threshold = request.threshold
    if threshold is not None:
        if threshold < 0.0 or threshold > 1.0:
            raise HTTPException(
                status_code=400,
                detail="El umbral debe estar entre 0.0 y 1.0"
            )
    
    # Validar top_k si se proporciona
    top_k = request.top_k
    if top_k is not None:
        if top_k < 1 or top_k > 50:
            raise HTTPException(
                status_code=400,
                detail="top_k debe estar entre 1 y 50"
            )
    
    # Validar longitud de caracteres (límite práctico)
    MAX_CHARS = 6000
    if len(text) > MAX_CHARS:
        raise HTTPException(
            status_code=400,
            detail=f"El texto es demasiado largo ({len(text)} caracteres). El máximo permitido es {MAX_CHARS} caracteres. Por favor, acorte el texto."
        )
    
    # Advertencia: El modelo procesará hasta MAX_LEN tokens (400)
    # Textos más largos se truncarán automáticamente
    # Estimación aproximada: 1 token ≈ 1 palabra ≈ 5-6 caracteres en español
    estimated_tokens = len(text.split())  # Estimación conservadora: 1 palabra = 1 token
    if estimated_tokens > MAX_LEN:
        logger.warning(f"Texto largo detectado: ~{estimated_tokens} palabras estimadas. El modelo truncará a {MAX_LEN} tokens.")
    
    try:
        # Realizar predicción
        result = predict(
            text=text,
            threshold=threshold,
            top_k=top_k
        )
        
        # Enriquecer con información de medidas
        enriched_predictions = enrich_predictions_with_measure_info(result['predictions'])
        
        # Si no hay etiquetas activas, devolver mensaje informativo
        if not result['active_labels']:
            return PredictionResponse(
                success=True,
                predictions=enriched_predictions[:10] if enriched_predictions else [],  # Top 10 para referencia
                active_labels=[],
                message="Para este texto, el modelo no encontró medidas de mitigación con confianza suficiente. Intenta reformular o proporcionar más detalles."
            )
        
        return PredictionResponse(
            success=True,
            predictions=enriched_predictions,
            active_labels=result['active_labels'],
            message=None
        )
        
    except Exception as e:
        logger.error(f"Error en predicción: {e}")
        logger.error(traceback.format_exc())
        raise HTTPException(
            status_code=500,
            detail=f"Error interno al procesar la predicción: {str(e)}"
        )


@app.get("/api/health")
async def health_check():
    """Endpoint de salud para verificar que la aplicación está funcionando."""
    info = get_model_info()
    return {
        "status": "healthy" if _model_loaded else "model_not_loaded",
        "model_info": info
    }


@app.get("/api/info")
async def get_info():
    """Devuelve información sobre el modelo y la aplicación."""
    return {
        "app_name": "MONITA",
        "app_full_name": "Modelo de Orientación basado en Narrativas para Inferencia de Tratamiento Ambiental",
        "version": "2.0.0-beta",
        "model_info": get_model_info(),
        "max_text_length_chars": 6000,
        "max_tokens_model": MAX_LEN,
        "note": "El modelo procesa hasta 400 tokens. Textos más largos se truncarán automáticamente.",
        "measures_loaded": _measures_df is not None,
        "num_measures": len(_measures_df) if _measures_df is not None else 0
    }


# Montar archivos estáticos si existen
static_dir = Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

