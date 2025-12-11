# Guía: Organizar Proyectos Completamente Independientes

Esta guía te ayuda a mantener proyectos completamente separados (diferente temática y tecnología) sin mezclarlos.

## Estructura Recomendada: Directorios Completamente Separados

### Opción 1: Por Tipo de Proyecto (RECOMENDADO)

```
C:\Users\paulo\OneDrive\Documentos\
│
├── UNIR\
│   └── TFM\
│       └── App\              # MONITA (TFM)
│
├── Proyectos\
│   ├── MiAppWeb\            # Nueva app web
│   ├── MiAppDatos\          # App de análisis de datos
│   ├── MiAppAPI\            # API REST
│   └── ...
│
└── Desarrollo\
    ├── ProyectoX\
    └── ProyectoY\
```

### Opción 2: Todo en una Carpeta de Proyectos

```
C:\Users\paulo\OneDrive\Documentos\Proyectos\
│
├── TFM_MONITA\              # Proyecto del TFM
│   └── App\
│
├── MiNuevaApp\              # Nueva app independiente
│
├── OtraApp\                 # Otra app diferente
│
└── ...
```

### Opción 3: Separación por Tecnología

```
C:\Users\paulo\OneDrive\Documentos\
│
├── Proyectos_Python\
│   ├── TFM_MONITA\
│   ├── MiAppPython\
│   └── ...
│
├── Proyectos_Web\
│   ├── MiAppReact\
│   ├── MiAppVue\
│   └── ...
│
└── Proyectos_Datos\
    ├── MiAppAnalisis\
    └── ...
```

## Mejores Prácticas para Proyectos Independientes

### 1. Cada Proyecto es Autocontenido

Cada proyecto debe tener TODO lo que necesita:

```
MiNuevaApp/
├── README.md                 # Documentación específica
├── requirements.txt          # Dependencias propias
├── .env                      # Configuración propia
├── .gitignore               # Ignorar archivos propios
├── venv/                    # Entorno virtual propio
├── src/ o app/              # Código fuente
├── tests/                   # Tests propios
└── docs/                    # Documentación propia
```

### 2. Entornos Virtuales Separados (OBLIGATORIO)

**NUNCA compartas el mismo entorno virtual entre proyectos diferentes.**

```bash
# MONITA
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App"
python -m venv venv_monita
venv_monita\Scripts\activate
pip install -r requirements.txt

# Nueva App (completamente diferente)
cd "C:\Users\paulo\OneDrive\Documentos\Proyectos\MiNuevaApp"
python -m venv venv_miapp
venv_miapp\Scripts\activate
pip install -r requirements.txt
```

### 3. Configuración Independiente

Cada proyecto tiene su propia configuración:

**MONITA/.env**:
```
MODEL_DIR=C:\Users\paulo\...\OutputModelos\...
PORT=8000
APP_NAME=MONITA
```

**MiNuevaApp/.env**:
```
DATABASE_URL=postgresql://...
API_KEY=abc123
PORT=3000
APP_NAME=MiNuevaApp
```

### 4. Scripts de Inicio Separados

**MONITA/run_monita.bat**:
```batch
@echo off
cd /d "%~dp0"
call venv_monita\Scripts\activate.bat
echo Iniciando MONITA en http://localhost:8000
python app.py
```

**MiNuevaApp/run_miapp.bat**:
```batch
@echo off
cd /d "%~dp0"
call venv_miapp\Scripts\activate.bat
echo Iniciando Mi Nueva App en http://localhost:3000
python main.py
```

### 5. README Específico para Cada Proyecto

Cada proyecto debe explicarse a sí mismo:

**MONITA/README.md**:
```markdown
# MONITA - Predicción de Medidas Ambientales
Proyecto del TFM para predicción de medidas de mitigación ambiental...
```

**MiNuevaApp/README.md**:
```markdown
# Mi Nueva App
Descripción completamente diferente...
Tecnologías: [lo que uses]
```

## Checklist para Nuevo Proyecto Independiente

### Antes de Empezar

- [ ] Decidir ubicación del proyecto (fuera de TFM si no está relacionado)
- [ ] Crear directorio con nombre descriptivo
- [ ] Crear entorno virtual nuevo
- [ ] Crear `requirements.txt` desde cero
- [ ] Crear `README.md` con descripción del proyecto
- [ ] Crear `.gitignore` apropiado

### Durante el Desarrollo

- [ ] Mantener dependencias en `requirements.txt` actualizado
- [ ] Documentar cambios en README o CHANGELOG
- [ ] No copiar código de otros proyectos sin necesidad
- [ ] Usar puertos diferentes si hay servidores web

### Estructura Mínima Recomendada

```
MiNuevaApp/
├── README.md
├── requirements.txt
├── .gitignore
├── .env                    # (opcional, no subir a git)
├── venv/                  # (no subir a git)
├── src/                   # o app/, o el nombre que prefieras
│   └── main.py           # o app.py, o index.py
├── tests/                # (opcional)
└── docs/                 # (opcional)
```

## Ejemplo: Crear Proyecto Completamente Nuevo

### Paso 1: Elegir Ubicación

```bash
# Si NO está relacionado con TFM, mejor fuera:
cd "C:\Users\paulo\OneDrive\Documentos"
mkdir Proyectos
cd Proyectos
mkdir MiNuevaApp
cd MiNuevaApp
```

### Paso 2: Crear Estructura Base

```bash
# Crear entorno virtual
python -m venv venv_miapp

# Activar
venv_miapp\Scripts\activate

# Crear estructura
mkdir src tests docs
```

### Paso 3: Instalar Dependencias Específicas

```bash
# Si es una app web diferente (ej: Flask en vez de FastAPI)
pip install flask flask-cors

# Si es una app de datos
pip install pandas numpy matplotlib

# Si es una app de API
pip install flask-restful requests

# Guardar dependencias
pip freeze > requirements.txt
```

### Paso 4: Crear Archivos Iniciales

**src/main.py** (o el nombre que prefieras):
```python
# Código completamente nuevo, sin relación con MONITA
```

**README.md**:
```markdown
# Mi Nueva App

## Descripción
[Descripción del proyecto, completamente diferente a MONITA]

## Tecnologías
- Python 3.x
- [Otras tecnologías específicas]

## Instalación
```bash
python -m venv venv_miapp
venv_miapp\Scripts\activate
pip install -r requirements.txt
```

## Uso
[Instrucciones específicas de este proyecto]
```

## Separación por Tecnología

Si tu nueva app usa tecnologías completamente diferentes:

### App con Django
```
MiAppDjango/
├── manage.py
├── venv_django/
├── requirements.txt        # Django, djangorestframework, etc.
└── mi_proyecto/
```

### App con Flask
```
MiAppFlask/
├── app.py
├── venv_flask/
├── requirements.txt        # Flask, flask-cors, etc.
└── templates/
```

### App de Análisis de Datos
```
MiAppDatos/
├── main.py
├── venv_datos/
├── requirements.txt        # pandas, numpy, matplotlib, jupyter
└── notebooks/
```

### App con FastAPI (pero diferente a MONITA)
```
MiAppAPI/
├── app.py
├── venv_api/
├── requirements.txt        # fastapi, sqlalchemy, etc.
└── models/
```

## Reglas de Oro

1. **✅ Cada proyecto en su propio directorio**
2. **✅ Cada proyecto con su propio entorno virtual**
3. **✅ Cada proyecto con su propio `requirements.txt`**
4. **✅ Cada proyecto con su propio README**
5. **✅ No compartir código entre proyectos a menos que sea librería común**
6. **✅ Usar puertos diferentes si corren simultáneamente**
7. **✅ Nombres descriptivos que indiquen qué es cada proyecto**

## Ejemplo de Organización Real

```
C:\Users\paulo\OneDrive\Documentos\
│
├── UNIR\
│   └── TFM\
│       └── App\                    # MONITA - FastAPI + TensorFlow
│           ├── venv_monita\
│           ├── app.py
│           └── requirements.txt   # fastapi, tensorflow, etc.
│
├── Proyectos\
│   ├── BlogPersonal\               # Blog - Django
│   │   ├── venv_blog\
│   │   ├── manage.py
│   │   └── requirements.txt       # django, pillow, etc.
│   │
│   ├── AnalisisVentas\            # Análisis - Pandas + Jupyter
│   │   ├── venv_analisis\
│   │   ├── main.py
│   │   └── requirements.txt       # pandas, numpy, matplotlib
│   │
│   └── APIRest\                   # API - FastAPI + SQLAlchemy
│       ├── venv_api\
│       ├── app.py
│       └── requirements.txt       # fastapi, sqlalchemy, psycopg2
```

## Resumen

Para una app **completamente independiente**:

1. **Créala en un directorio separado** (fuera de TFM si no está relacionada)
2. **Usa un entorno virtual nuevo** (nunca compartas venv)
3. **Define sus propias dependencias** (requirements.txt desde cero)
4. **Documenta independientemente** (README propio)
5. **Usa configuración propia** (.env, puertos, etc.)
6. **Mantén código separado** (no copies de otros proyectos innecesariamente)

Con esto, tendrás proyectos completamente aislados y organizados. 🚀



