# Guía de Instalación

## Opción 1: Usar Anaconda Prompt (RECOMENDADO)

### Paso 1: Abrir Anaconda Prompt
- Busca "Anaconda Prompt" en el menú de inicio de Windows
- O abre Anaconda Navigator y luego "Open Terminal"

### Paso 2: Navegar al directorio de la aplicación
```bash
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App"
```

### Paso 3: Crear un entorno conda (opcional pero recomendado)
```bash
# Crear entorno nuevo para la aplicación
conda create -n prediccion_ambiental python=3.10
conda activate prediccion_ambiental
```

### Paso 4: Instalar dependencias
```bash
# Instalar desde requirements.txt
pip install -r requirements.txt

# O instalar TensorFlow desde conda (más estable)
conda install tensorflow -c conda-forge
pip install fastapi uvicorn pandas openpyxl pydantic
```

### Paso 5: Verificar instalación
```bash
python -c "import tensorflow as tf; import fastapi; print('✅ Todo instalado correctamente')"
```

---

## Opción 2: Usar CMD (Command Prompt)

Si prefieres usar CMD normal:

### Paso 1: Abrir CMD
- Presiona `Win + R`, escribe `cmd` y presiona Enter

### Paso 2: Navegar al directorio
```bash
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App"
```

### Paso 3: Instalar dependencias
```bash
pip install -r requirements.txt
```

**Nota**: Asegúrate de que Python esté en el PATH. Si instalaste Python desde python.org, debería funcionar. Si solo tienes Anaconda, usa Anaconda Prompt.

---

## ¿Cuál usar?

### Usa Anaconda Prompt si:
- ✅ Ya tienes Anaconda instalado
- ✅ El modelo se entrenó en Anaconda (como parece ser tu caso)
- ✅ Quieres mantener consistencia con el entorno del notebook
- ✅ Necesitas gestionar múltiples entornos de Python

### Usa CMD si:
- ✅ Tienes Python instalado independientemente (no Anaconda)
- ✅ Prefieres un entorno más simple
- ✅ No necesitas las herramientas de conda

---

## Verificación Rápida

Después de instalar, verifica que todo funciona:

```bash
python -c "import tensorflow as tf; print('TensorFlow:', tf.__version__)"
python -c "import fastapi; print('FastAPI instalado')"
python -c "import pandas; print('Pandas instalado')"
```

---

## Solución de Problemas

### Error: "pip no se reconoce como comando"
- Usa Anaconda Prompt en lugar de CMD
- O agrega Python al PATH del sistema

### Error: "No se puede instalar TensorFlow"
- En Anaconda: `conda install tensorflow -c conda-forge`
- O instala una versión específica: `pip install tensorflow==2.13.0`

### Error: "Conflicto de versiones"
- Crea un entorno conda nuevo: `conda create -n prediccion_ambiental python=3.10`
- Actívalo: `conda activate prediccion_ambiental`
- Luego instala las dependencias

---

## Recomendación Final

**Para tu caso específico, usa Anaconda Prompt** porque:
1. Ya tienes Anaconda instalado (según las rutas del notebook)
2. El modelo se entrenó probablemente en ese entorno
3. TensorFlow/Keras funcionan mejor en entornos conda
4. Puedes mantener el entorno del notebook separado del de la app




