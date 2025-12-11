# Guía: Cómo Crear Otra Aplicación Sin Mezclarla con MONITA

Esta guía te ayudará a organizar múltiples proyectos de forma clara y separada.

## Opción 1: Estructura de Directorios Separados (RECOMENDADO)

### Estructura Recomendada

```
C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\
│
├── App\                          # Proyecto MONITA actual
│   ├── app.py
│   ├── model_utils.py
│   ├── requirements.txt
│   ├── static\
│   ├── templates\
│   └── ...
│
├── App2\                         # Nueva aplicación
│   ├── app.py
│   ├── requirements.txt
│   ├── static\
│   ├── templates\
│   └── ...
│
├── App3\                         # Otra aplicación
│   └── ...
│
└── OutputModelos\                # Modelos compartidos (si aplica)
    └── run_20251112_115859\
```

### Ventajas
- ✅ Separación completa de proyectos
- ✅ Cada proyecto tiene su propio `requirements.txt`
- ✅ Fácil de navegar y encontrar archivos
- ✅ No hay riesgo de sobrescribir archivos

### Pasos para Crear Nueva App

1. **Crear el directorio**:
```bash
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM"
mkdir App2
cd App2
```

2. **Crear estructura básica**:
```bash
mkdir static
mkdir templates
```

3. **Crear archivos iniciales**:
   - `app.py` (tu nuevo backend)
   - `requirements.txt` (dependencias específicas)
   - `README.md` (documentación del nuevo proyecto)

4. **Usar entorno virtual separado** (ver Opción 2)

---

## Opción 2: Entornos Virtuales (MUY RECOMENDADO)

Cada proyecto debe tener su propio entorno virtual de Python para evitar conflictos de dependencias.

### Crear Entorno Virtual para MONITA

```bash
# Desde el directorio de MONITA
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App"
python -m venv venv_monita
venv_monita\Scripts\activate
pip install -r requirements.txt
```

### Crear Entorno Virtual para Nueva App

```bash
# Desde el directorio de la nueva app
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App2"
python -m venv venv_app2
venv_app2\Scripts\activate
pip install -r requirements.txt
```

### Ventajas de Entornos Virtuales
- ✅ Dependencias aisladas por proyecto
- ✅ Puedes tener diferentes versiones de las mismas librerías
- ✅ No contamina el Python global
- ✅ Fácil de recrear si algo se rompe

### Scripts de Activación

Crea un script para cada proyecto:

**App/activate_monita.bat**:
```batch
@echo off
call venv_monita\Scripts\activate.bat
echo Entorno MONITA activado
```

**App2/activate_app2.bat**:
```batch
@echo off
call venv_app2\Scripts\activate.bat
echo Entorno App2 activado
```

---

## Opción 3: Usar Diferentes Puertos

Si ambas apps corren al mismo tiempo, usa puertos diferentes:

### MONITA (puerto 8000)
```python
# app.py de MONITA
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Nueva App (puerto 8001)
```python
# app.py de la nueva app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Scripts de Inicio Separados

**App/run_monita.bat**:
```batch
@echo off
call venv_monita\Scripts\activate.bat
echo Iniciando MONITA en http://localhost:8000
python app.py
```

**App2/run_app2.bat**:
```batch
@echo off
call venv_app2\Scripts\activate.bat
echo Iniciando App2 en http://localhost:8001
python app.py
```

---

## Opción 4: Estructura con Workspace (Para IDEs)

Si usas VS Code o PyCharm, puedes crear workspaces separados:

### VS Code Workspace

**MONITA.code-workspace**:
```json
{
    "folders": [
        {
            "path": "App"
        }
    ],
    "settings": {
        "python.defaultInterpreterPath": "${workspaceFolder}/venv_monita/Scripts/python.exe"
    }
}
```

**App2.code-workspace**:
```json
{
    "folders": [
        {
            "path": "App2"
        }
    ],
    "settings": {
        "python.defaultInterpreterPath": "${workspaceFolder}/venv_app2/Scripts/python.exe"
    }
}
```

---

## Mejores Prácticas

### 1. Nombres Descriptivos
- ✅ `App_MONITA` o `MONITA_App`
- ✅ `App_Prediccion_Ambiental`
- ❌ Evita nombres genéricos como `App`, `App2`, `Proyecto`

### 2. README en Cada Proyecto
Cada proyecto debe tener su propio README.md con:
- Descripción del proyecto
- Cómo instalar
- Cómo ejecutar
- Dependencias específicas

### 3. .gitignore Separado
Cada proyecto debe tener su propio `.gitignore`:
```
# .gitignore para cada proyecto
__pycache__/
*.pyc
venv*/
*.log
.env
```

### 4. Variables de Entorno
Si necesitas configuraciones diferentes, usa archivos `.env`:

**App/.env**:
```
MODEL_DIR=C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\OutputModelos\run_20251112_115859
PORT=8000
APP_NAME=MONITA
```

**App2/.env**:
```
PORT=8001
APP_NAME=App2
DATABASE_URL=sqlite:///app2.db
```

### 5. Estructura de Archivos Consistente
Mantén una estructura similar en todos los proyectos:
```
Proyecto/
├── app.py              # o main.py
├── requirements.txt
├── README.md
├── .env                # (opcional)
├── .gitignore
├── static/
├── templates/
├── venv/               # (no subir a git)
└── tests/              # (opcional)
```

---

## Ejemplo Completo: Crear Nueva App desde Cero

### Paso 1: Crear Estructura
```bash
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM"
mkdir MiNuevaApp
cd MiNuevaApp
mkdir static templates
```

### Paso 2: Crear Entorno Virtual
```bash
python -m venv venv_miapp
venv_miapp\Scripts\activate
```

### Paso 3: Crear requirements.txt
```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic>=2.0.0
```

### Paso 4: Instalar Dependencias
```bash
pip install -r requirements.txt
```

### Paso 5: Crear app.py
```python
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI(title="Mi Nueva App", version="1.0.0")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return "<h1>Mi Nueva App</h1>"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Paso 6: Crear Script de Inicio
**run_miapp.bat**:
```batch
@echo off
call venv_miapp\Scripts\activate.bat
echo Iniciando Mi Nueva App en http://localhost:8001
python app.py
pause
```

### Paso 7: Crear README.md
```markdown
# Mi Nueva App

Descripción de la aplicación...

## Instalación
```bash
pip install -r requirements.txt
```

## Ejecución
```bash
run_miapp.bat
```
```

---

## Checklist al Crear Nueva App

- [ ] Directorio separado creado
- [ ] Entorno virtual creado y activado
- [ ] `requirements.txt` con dependencias específicas
- [ ] `app.py` o `main.py` con puerto diferente
- [ ] `README.md` con documentación
- [ ] Script de inicio (`.bat` o `.sh`)
- [ ] `.gitignore` configurado
- [ ] Variables de entorno (si aplica) en `.env`
- [ ] Estructura de carpetas (`static/`, `templates/`, etc.)

---

## Resumen de Recomendaciones

1. **✅ Usa directorios separados** para cada proyecto
2. **✅ Usa entornos virtuales** para cada proyecto
3. **✅ Usa puertos diferentes** si corren simultáneamente
4. **✅ Documenta cada proyecto** con su propio README
5. **✅ Nombra descriptivamente** cada proyecto
6. **✅ Mantén estructura consistente** entre proyectos

Con esta organización, podrás tener múltiples aplicaciones sin conflictos ni mezclas.

