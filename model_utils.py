"""
Utilidades para cargar y usar el modelo BiGRU+fastText entrenado.
"""
import os
import pickle
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# Configuración del modelo (debe coincidir con el entrenamiento)
MAX_LEN = 400
VOCAB_SIZE = 30000

# Rutas por defecto (se pueden sobrescribir)
DEFAULT_MODEL_DIR = r"C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\OutputModelos\run_20251112_115859"
DEFAULT_MODEL_PATH = os.path.join(DEFAULT_MODEL_DIR, "best_bigru_fasttext.keras")
DEFAULT_TOKENIZER_PATH = os.path.join(DEFAULT_MODEL_DIR, "tokenizer.pkl")
DEFAULT_THRESHOLDS_PATH = os.path.join(DEFAULT_MODEL_DIR, "thresholds_bigru_fasttext.npy")

# Variables globales para el modelo cargado
_model = None
_tokenizer = None
_thresholds = None
_label_names = None


def load_model_artifacts(model_dir=None, model_path=None, tokenizer_path=None, thresholds_path=None):
    """
    Carga el modelo, tokenizer y umbrales desde archivos guardados.
    
    Args:
        model_dir: Directorio base donde están los archivos (opcional)
        model_path: Ruta completa al archivo .keras del modelo (opcional)
        tokenizer_path: Ruta completa al archivo .pkl del tokenizer (opcional)
        thresholds_path: Ruta completa al archivo .npy de umbrales (opcional)
    
    Returns:
        tuple: (model, tokenizer, thresholds, label_names)
    """
    global _model, _tokenizer, _thresholds, _label_names
    
    # Usar rutas por defecto si no se especifican
    if model_dir:
        model_path = model_path or os.path.join(model_dir, "best_bigru_fasttext.keras")
        tokenizer_path = tokenizer_path or os.path.join(model_dir, "tokenizer.pkl")
        thresholds_path = thresholds_path or os.path.join(model_dir, "thresholds_bigru_fasttext.npy")
    else:
        model_path = model_path or DEFAULT_MODEL_PATH
        tokenizer_path = tokenizer_path or DEFAULT_TOKENIZER_PATH
        thresholds_path = thresholds_path or DEFAULT_THRESHOLDS_PATH
    
    # Cargar modelo
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"No se encontró el modelo en: {model_path}")
    
    logger.info(f"Cargando modelo desde: {model_path}")
    _model = tf.keras.models.load_model(model_path)
    
    # Cargar tokenizer
    if not os.path.exists(tokenizer_path):
        raise FileNotFoundError(f"No se encontró el tokenizer en: {tokenizer_path}")
    
    logger.info(f"Cargando tokenizer desde: {tokenizer_path}")
    with open(tokenizer_path, "rb") as f:
        _tokenizer = pickle.load(f)
    
    # Cargar umbrales
    if os.path.exists(thresholds_path):
        logger.info(f"Cargando umbrales desde: {thresholds_path}")
        _thresholds = np.load(thresholds_path)
    else:
        logger.warning(f"No se encontraron umbrales en {thresholds_path}, usando 0.5 por defecto")
        # Necesitamos saber el número de etiquetas para crear umbrales por defecto
        # Esto se establecerá cuando carguemos label_names
    
    # Cargar label_names desde el Excel o desde un archivo guardado
    # Por ahora, intentamos inferirlos del modelo o los creamos desde el Excel
    _label_names = _load_label_names(model_dir or DEFAULT_MODEL_DIR)
    
    # Si no hay umbrales pero tenemos label_names, crear umbrales por defecto
    if _thresholds is None and _label_names is not None:
        _thresholds = np.full(len(_label_names), 0.5, dtype=np.float32)
        logger.info(f"Usando umbral por defecto 0.5 para {len(_label_names)} etiquetas")
    
    logger.info(f"Modelo cargado: {len(_label_names)} etiquetas, umbrales shape: {_thresholds.shape}")
    
    return _model, _tokenizer, _thresholds, _label_names


def _load_label_names(model_dir):
    """
    Intenta cargar los nombres de las etiquetas desde varios lugares posibles.
    """
    # Opción 1: Desde el directorio actual (App/) si existe label_names.json
    current_dir = os.path.dirname(__file__)
    local_label_names = os.path.join(current_dir, "label_names.json")
    if os.path.exists(local_label_names):
        import json
        with open(local_label_names, "r", encoding="utf-8") as f:
            labels = json.load(f)
            logger.info(f"Etiquetas cargadas desde App/label_names.json: {len(labels)} etiquetas")
            return labels
    
    # Opción 2: Desde un archivo JSON en el directorio del modelo
    label_names_path = os.path.join(model_dir, "label_names.json")
    if os.path.exists(label_names_path):
        import json
        with open(label_names_path, "r", encoding="utf-8") as f:
            labels = json.load(f)
            logger.info(f"Etiquetas cargadas desde modelo: {len(labels)} etiquetas")
            return labels
    
    # Opción 3: Desde un archivo pickle
    label_names_pkl = os.path.join(model_dir, "label_names.pkl")
    if os.path.exists(label_names_pkl):
        with open(label_names_pkl, "rb") as f:
            labels = pickle.load(f)
            logger.info(f"Etiquetas cargadas desde pickle: {len(labels)} etiquetas")
            return labels
    
    # Opción 4: Inferir desde los resultados de test (leer CSV)
    resultados_path = os.path.join(model_dir, "resultados_test_bigru_fasttext.csv")
    if os.path.exists(resultados_path):
        import pandas as pd
        import ast
        df = pd.read_csv(resultados_path)
        # Extraer todas las etiquetas únicas de las columnas Etiquetas_verdaderas y Etiquetas_predichas
        all_labels = set()
        for col in ['Etiquetas_verdaderas', 'Etiquetas_predichas']:
            if col in df.columns:
                for val in df[col]:
                    if isinstance(val, str):
                        # Parsear la lista de strings
                        try:
                            labels = ast.literal_eval(val)
                            all_labels.update(labels)
                        except:
                            pass
        
        if all_labels:
            # Ordenar las etiquetas de manera consistente
            # Primero EXC9999, luego el resto alfabéticamente
            sorted_labels = sorted(all_labels)
            if 'EXC9999' in sorted_labels:
                sorted_labels.remove('EXC9999')
                sorted_labels.insert(0, 'EXC9999')
            logger.info(f"Etiquetas inferidas desde CSV: {len(sorted_labels)} etiquetas")
            # Guardar para uso futuro
            try:
                import json
                with open(local_label_names, "w", encoding="utf-8") as f:
                    json.dump(sorted_labels, f, ensure_ascii=False, indent=2)
                logger.info(f"Etiquetas guardadas en {local_label_names} para uso futuro")
            except:
                pass
            return sorted_labels
    
    logger.warning("No se pudieron cargar label_names automáticamente")
    return None


def preprocess_text(text, max_len=MAX_LEN):
    """
    Preprocesa un texto para la inferencia del modelo.
    
    Args:
        text: Texto en español a preprocesar
        max_len: Longitud máxima de la secuencia (por defecto MAX_LEN)
    
    Returns:
        ndarray: Secuencia tokenizada y paddeada
    """
    if _tokenizer is None:
        raise ValueError("El tokenizer no ha sido cargado. Llama a load_model_artifacts() primero.")
    
    # Limpieza mínima (solo lowercase si se hizo en entrenamiento)
    # En el notebook no veo limpieza explícita, así que solo tokenizamos
    text_clean = str(text).strip()
    
    # Tokenizar
    sequence = _tokenizer.texts_to_sequences([text_clean])
    
    # Padding/truncado
    padded = pad_sequences(sequence, maxlen=max_len, padding='post', truncating='post')
    
    return padded


def predict(text, threshold=None, top_k=None):
    """
    Realiza una predicción sobre un texto.
    
    Args:
        text: Texto en español a predecir
        threshold: Umbral para decidir etiquetas activas (None = usar umbrales por etiqueta)
        top_k: Número de etiquetas top a devolver (None = todas las que superen el umbral)
    
    Returns:
        dict: {
            'predictions': lista de tuplas (label_name, probability, is_active),
            'probabilities': array completo de probabilidades,
            'active_labels': lista de etiquetas activas
        }
    """
    if _model is None or _tokenizer is None:
        raise ValueError("El modelo no ha sido cargado. Llama a load_model_artifacts() primero.")
    
    if _label_names is None:
        raise ValueError("Los nombres de etiquetas no están disponibles.")
    
    # Preprocesar texto
    sequence = preprocess_text(text)
    
    # Predicción
    probabilities = _model.predict(sequence, verbose=0)[0]  # [0] porque es un batch de 1
    
    # Aplicar umbrales
    if threshold is None:
        # Usar umbrales por etiqueta si están disponibles
        if _thresholds is not None:
            active_mask = probabilities >= _thresholds
        else:
            # Umbral global por defecto
            active_mask = probabilities >= 0.5
    else:
        # Umbral global proporcionado
        active_mask = probabilities >= threshold
    
    # Obtener índices activos
    active_indices = np.where(active_mask)[0]
    
    # Crear lista de predicciones con probabilidades
    predictions = []
    for i, label_name in enumerate(_label_names):
        prob = float(probabilities[i])
        is_active = i in active_indices
        predictions.append({
            'label': label_name,
            'probability': prob,
            'is_active': is_active
        })
    
    # Ordenar por probabilidad descendente
    predictions.sort(key=lambda x: x['probability'], reverse=True)
    
    # Aplicar top_k si se especifica
    if top_k is not None:
        # Mostrar top_k, pero marcar solo las activas
        top_predictions = predictions[:top_k]
        active_labels = [p['label'] for p in top_predictions if p['is_active']]
    else:
        # Solo las activas
        top_predictions = [p for p in predictions if p['is_active']]
        active_labels = [p['label'] for p in top_predictions]
    
    return {
        'predictions': top_predictions,
        'probabilities': probabilities.tolist(),
        'active_labels': active_labels,
        'all_predictions': predictions  # Todas ordenadas por probabilidad
    }


def get_model_info():
    """Devuelve información sobre el modelo cargado."""
    return {
        'max_len': MAX_LEN,
        'vocab_size': VOCAB_SIZE,
        'num_labels': len(_label_names) if _label_names else None,
        'model_loaded': _model is not None,
        'tokenizer_loaded': _tokenizer is not None,
        'thresholds_loaded': _thresholds is not None,
        'label_names_loaded': _label_names is not None
    }

