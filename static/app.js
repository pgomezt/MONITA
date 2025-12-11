// JavaScript para la aplicación de predicción

const API_BASE = '/api';

// Elementos del DOM
const form = document.getElementById('predictionForm');
const textInput = document.getElementById('textInput');
const charCount = document.getElementById('charCount');
const wordCount = document.getElementById('wordCount');
const predictBtn = document.getElementById('predictBtn');
const loadingSpinner = document.getElementById('loadingSpinner');
const btnText = document.getElementById('btnText');
const resultsCard = document.getElementById('resultsCard');
const resultsContent = document.getElementById('resultsContent');
const errorAlert = document.getElementById('errorAlert');
const errorMessage = document.getElementById('errorMessage');
const warningAlert = document.getElementById('warningAlert');
const warningMessage = document.getElementById('warningMessage');

// Contador de caracteres y palabras
textInput.addEventListener('input', function() {
    const text = this.value;
    const chars = text.length;
    const words = text.trim() ? text.trim().split(/\s+/).length : 0;
    const MAX_CHARS = 6000;
    const MAX_TOKENS_MODEL = 400;
    
    charCount.textContent = chars;
    wordCount.textContent = words;
    
    const charWarning = document.getElementById('charWarning');
    
    // Advertencia visual por caracteres
    if (chars > MAX_CHARS) {
        charCount.style.color = '#dc3545';
        charCount.style.fontWeight = 'bold';
        if (charWarning) {
            charWarning.textContent = `⚠️ Excede el límite de ${MAX_CHARS} caracteres`;
            charWarning.classList.remove('d-none');
        }
    } else if (chars > MAX_CHARS * 0.9) { // 90% del límite
        charCount.style.color = '#ffc107';
        charCount.style.fontWeight = 'normal';
        if (charWarning) {
            charWarning.textContent = `⚠️ Cerca del límite`;
            charWarning.classList.remove('d-none');
        }
    } else {
        charCount.style.color = '';
        charCount.style.fontWeight = 'normal';
        if (charWarning) {
            charWarning.classList.add('d-none');
        }
    }
    
    // Advertencia por tokens estimados (información, no bloquea)
    const estimatedTokens = words;
    if (estimatedTokens > MAX_TOKENS_MODEL * 1.5) {
        wordCount.style.color = '#ffc107';
    } else {
        wordCount.style.color = '';
    }
});

// Manejo del formulario
form.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const text = textInput.value.trim();
    
    // Validación básica
    if (!text) {
        showError('Por favor, ingrese un texto para analizar.');
        return;
    }
    
    // Validar longitud de caracteres
    const MAX_CHARS = 6000;
    if (text.length > MAX_CHARS) {
        showError(`El texto es demasiado largo (${text.length} caracteres). El máximo permitido es ${MAX_CHARS} caracteres. Por favor, acorte el texto.`);
        return;
    }
    
    // Ocultar resultados y errores previos
    hideAllMessages();
    
    // Advertencia si es muy largo (pero no bloquear) - mostrar después de ocultar otros mensajes
    const words = text.split(/\s+/).length;
    const estimatedTokens = words; // Estimación conservadora: 1 palabra ≈ 1 token
    const MAX_TOKENS_MODEL = 400;
    
    // Mostrar advertencia si supera el límite del modelo, pero permitir continuar
    if (estimatedTokens > MAX_TOKENS_MODEL * 1.5) { // Advertir si es > 600 tokens (~1.5x el límite)
        // No mostrar aquí, se mostrará después si es necesario
        // La advertencia se mostrará después de la predicción si el texto fue truncado
    }
    
    // Mostrar loading
    setLoading(true);
    
    // Preparar request
    const thresholdInput = document.getElementById('thresholdInput').value.trim();
    const topKInput = document.getElementById('topKInput').value.trim();
    
    const requestBody = {
        text: text
    };
    
    // Solo agregar threshold si tiene un valor válido
    if (thresholdInput && !isNaN(thresholdInput) && thresholdInput !== '') {
        const thresholdValue = parseFloat(thresholdInput);
        if (thresholdValue >= 0 && thresholdValue <= 1) {
            requestBody.threshold = thresholdValue;
        }
    }
    
    // Solo agregar top_k si tiene un valor válido
    if (topKInput && !isNaN(topKInput) && topKInput !== '') {
        const topKValue = parseInt(topKInput);
        if (topKValue >= 1 && topKValue <= 50) {
            requestBody.top_k = topKValue;
        }
    }
    
    try {
        const response = await fetch(`${API_BASE}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestBody)
        });
        
        let data;
        try {
            data = await response.json();
        } catch (e) {
            // Si la respuesta no es JSON, leer como texto
            const text = await response.text();
            throw new Error(`Error del servidor: ${text}`);
        }
        
        if (!response.ok) {
            // Manejar errores de validación de FastAPI (422)
            if (response.status === 422 && data.detail) {
                let errorDetails = '';
                if (Array.isArray(data.detail)) {
                    errorDetails = data.detail.map(e => {
                        const field = e.loc ? e.loc.join('.') : 'campo';
                        return `${field}: ${e.msg}`;
                    }).join('; ');
                } else if (typeof data.detail === 'string') {
                    errorDetails = data.detail;
                } else {
                    errorDetails = JSON.stringify(data.detail);
                }
                throw new Error(`Error de validación: ${errorDetails}`);
            }
            throw new Error(data.detail || data.message || `Error ${response.status}: ${response.statusText}`);
        }
        
        // Mostrar resultados
        displayResults(data);
        
    } catch (error) {
        console.error('Error:', error);
        let errorMsg = 'Error al procesar la solicitud. Por favor, intente nuevamente.';
        
        // Intentar extraer mensaje de error más detallado
        if (error.message) {
            errorMsg = error.message;
        } else if (typeof error === 'object' && error.detail) {
            // Si es un error de FastAPI
            if (Array.isArray(error.detail)) {
                errorMsg = error.detail.map(e => e.msg || JSON.stringify(e)).join(', ');
            } else if (typeof error.detail === 'string') {
                errorMsg = error.detail;
            }
        }
        
        showError(errorMsg);
    } finally {
        setLoading(false);
    }
});

function setLoading(loading) {
    if (loading) {
        predictBtn.disabled = true;
        loadingSpinner.classList.remove('d-none');
        btnText.textContent = 'Procesando...';
    } else {
        predictBtn.disabled = false;
        loadingSpinner.classList.add('d-none');
        btnText.textContent = 'Predecir Medidas';
    }
}

function displayResults(data) {
    if (!data.success) {
        showError(data.error || 'Error en la predicción');
        return;
    }
    
    // Si hay mensaje informativo (sin etiquetas activas)
    if (data.message) {
        showWarning(data.message);
    }
    
    const predictions = data.predictions || [];
    const activeLabels = data.active_labels || [];
    
    if (predictions.length === 0) {
        resultsContent.innerHTML = '<p class="text-muted">No se encontraron predicciones.</p>';
        resultsCard.classList.remove('d-none');
        return;
    }
    
    // Construir HTML de resultados
    let html = '';
    
    if (activeLabels.length > 0) {
        html += `<div class="alert alert-success mb-3">
            <strong>${activeLabels.length}</strong> medida(s) de mitigación identificada(s) con confianza suficiente.
        </div>`;
    }
    
    html += '<div class="predictions-list">';
    
    predictions.forEach((pred, index) => {
        const isActive = pred.is_active;
        const prob = (pred.probability * 100).toFixed(2);
        const probClass = pred.probability >= 0.7 ? 'probability-high' : 
                         pred.probability >= 0.5 ? 'probability-medium' : 'probability-low';
        
        html += `<div class="prediction-item ${isActive ? 'active' : 'inactive'} fade-in">`;
        html += `<div class="d-flex justify-content-between align-items-start mb-2">`;
        html += `<div>`;
        html += `<span class="label-code">${pred.label}</span>`;
        html += `</div>`;
        html += `<span class="badge ${probClass} probability-badge">${prob}%</span>`;
        html += `</div>`;
        
        if (pred.measure_info) {
            html += `<div class="measure-name">${pred.measure_info.NombreMedida}</div>`;
            if (pred.measure_info.ImpactoMedida && pred.measure_info.ImpactoMedida !== 'N/A') {
                html += `<div class="measure-impact">${pred.measure_info.ImpactoMedida}</div>`;
            }
        }
        
        if (!isActive) {
            html += `<div class="text-muted small mt-2"><em>Esta medida no supera el umbral de confianza configurado.</em></div>`;
        }
        
        html += `</div>`;
    });
    
    html += '</div>';
    
    resultsContent.innerHTML = html;
    resultsCard.classList.remove('d-none');
    
    // Scroll suave a los resultados
    resultsCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    errorMessage.textContent = message;
    errorAlert.classList.remove('d-none');
    errorAlert.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showWarning(message) {
    warningMessage.textContent = message;
    warningAlert.classList.remove('d-none');
    warningAlert.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function hideAllMessages() {
    errorAlert.classList.add('d-none');
    warningAlert.classList.add('d-none');
    resultsCard.classList.add('d-none');
}

// Botón para limpiar el textarea
const clearTextBtn = document.getElementById('clearTextBtn');
if (clearTextBtn) {
    clearTextBtn.addEventListener('click', function() {
        textInput.value = '';
        textInput.dispatchEvent(new Event('input')); // Disparar evento para actualizar contadores
        textInput.focus(); // Enfocar el textarea después de limpiar
    });
}

// Verificar salud de la API al cargar
window.addEventListener('load', async function() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        const data = await response.json();
        
        if (data.status !== 'healthy') {
            showWarning('El modelo puede no estar completamente cargado. Algunas funcionalidades pueden no estar disponibles.');
        }
    } catch (error) {
        console.warn('No se pudo verificar el estado de la API:', error);
    }
});

