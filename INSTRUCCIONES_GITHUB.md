# Instrucciones para Desplegar MONITA a GitHub

## ⚠️ Requisito Previo: Instalar Git

Para desplegar la aplicación a GitHub, necesitas tener Git instalado.

### Instalar Git en Windows

1. **Descargar Git:**
   - Ve a: https://git-scm.com/download/win
   - Descarga el instalador para Windows

2. **Instalar Git:**
   - Ejecuta el instalador
   - Acepta las opciones por defecto (recomendado)
   - Asegúrate de que "Add Git to PATH" esté marcado

3. **Verificar instalación:**
   ```powershell
   git --version
   ```

## 🚀 Método Rápido: Usar el Script Automático

Una vez que Git esté instalado:

1. **Ejecuta el script:**
   ```powershell
   .\desplegar_a_github.bat
   ```

2. **Sigue las instrucciones en pantalla**

3. **Autenticación en GitHub:**
   - Se te pedirá usuario y contraseña
   - **Recomendado:** Usa un Personal Access Token en lugar de tu contraseña
   - Para crear un token: https://github.com/settings/tokens
   - Permisos necesarios: `repo` (acceso completo a repositorios)

## 📝 Método Manual: Comandos Paso a Paso

Si prefieres hacerlo manualmente:

### Paso 1: Inicializar Repositorio

```powershell
# Navegar al directorio
cd "C:\Users\paulo\OneDrive\Documentos\UNIR\TFM\App"

# Inicializar Git (si no está inicializado)
git init

# Configurar usuario
git config user.email "pigt@yahoo.com"
git config user.name "Paulo Ivan Gomez"
```

### Paso 2: Agregar Remote

```powershell
# Agregar repositorio remoto
git remote add origin https://github.com/pgomezt/MONITA.git

# Si ya existe, actualizarlo:
git remote set-url origin https://github.com/pgomezt/MONITA.git
```

### Paso 3: Agregar Archivos

```powershell
# Agregar todos los archivos
git add .

# Verificar qué se va a subir
git status
```

### Paso 4: Hacer Commit

```powershell
git commit -m "Despliegue inicial de MONITA - Aplicación FastAPI para predicción de medidas ambientales"
```

### Paso 5: Subir a GitHub

```powershell
# Intentar con 'main' primero
git branch -M main
git push -u origin main

# Si falla, intentar con 'master'
git branch -M master
git push -u origin master
```

## 🔐 Autenticación en GitHub

GitHub ya no acepta contraseñas para autenticación desde la línea de comandos. Necesitas usar un **Personal Access Token**.

### Crear un Personal Access Token

1. Ve a: https://github.com/settings/tokens
2. Click en "Generate new token" → "Generate new token (classic)"
3. Configura:
   - **Note:** "MONITA Deployment"
   - **Expiration:** Elige una fecha (o "No expiration" para desarrollo)
   - **Scopes:** Marca `repo` (acceso completo a repositorios)
4. Click en "Generate token"
5. **⚠️ COPIA EL TOKEN INMEDIATAMENTE** (solo se muestra una vez)

### Usar el Token

Cuando Git te pida credenciales:
- **Username:** `pgomezt` (tu usuario de GitHub)
- **Password:** Pega el token que acabas de crear

## 📋 Archivos que se Subirán

El archivo `.gitignore` está configurado para excluir:
- ✅ Archivos compilados de Python (`__pycache__/`, `*.pyc`)
- ✅ Entornos virtuales
- ✅ Archivos temporales
- ✅ Configuraciones de IDE

**Archivos importantes que SÍ se subirán:**
- ✅ `app.py` - Aplicación principal
- ✅ `model_utils.py` - Utilidades del modelo
- ✅ `requirements.txt` - Dependencias
- ✅ `Dockerfile` - Configuración Docker
- ✅ `templates/` - Plantillas HTML
- ✅ `static/` - Archivos estáticos
- ✅ `modelo/` - Archivos del modelo (si no están en .gitignore)
- ✅ `MedidasAmbientales.xlsx` - Datos de medidas
- ✅ `label_names.json` - Nombres de etiquetas
- ✅ Documentación (guías, README, etc.)

## ⚠️ Consideraciones sobre el Modelo

El modelo puede ser grande (>100 MB). GitHub tiene límites:
- **Archivos individuales:** Máximo 100 MB
- **Repositorio completo:** Recomendado <1 GB

**Opciones:**

1. **Subir el modelo** (si es <100 MB por archivo):
   - El `.gitignore` actual NO excluye el modelo
   - Se subirá automáticamente

2. **Usar Git LFS** (para archivos grandes):
   ```powershell
   # Instalar Git LFS
   git lfs install
   
   # Rastrear archivos del modelo
   git lfs track "*.keras"
   git lfs track "*.pkl"
   git lfs track "*.npy"
   
   git add .gitattributes
   git add modelo/
   ```

3. **Excluir el modelo** (usar Cloud Storage):
   - Edita `.gitignore` y descomenta las líneas del modelo
   - Sube el modelo a Cloud Storage (ver `GUIA_DESPLIEGUE_CLOUD_RUN.md`)

## 🔄 Actualizar el Repositorio

Para futuras actualizaciones:

```powershell
# Agregar cambios
git add .

# Hacer commit
git commit -m "Descripción de los cambios"

# Subir cambios
git push origin main
```

## ✅ Verificar el Despliegue

Después del push, verifica en:
- https://github.com/pgomezt/MONITA

Deberías ver todos los archivos del proyecto.

## 🆘 Solución de Problemas

### Error: "remote origin already exists"
```powershell
git remote remove origin
git remote add origin https://github.com/pgomezt/MONITA.git
```

### Error: "failed to push some refs"
```powershell
# Si el repositorio en GitHub tiene contenido, hacer pull primero
git pull origin main --allow-unrelated-histories
git push origin main
```

### Error: "authentication failed"
- Verifica que estés usando un Personal Access Token, no tu contraseña
- Asegúrate de que el token tenga permisos `repo`

### Error: "branch 'main' does not exist"
```powershell
# Crear y cambiar a la rama main
git checkout -b main
git push -u origin main
```

## 📚 Recursos Adicionales

- **Documentación de Git:** https://git-scm.com/doc
- **GitHub Docs:** https://docs.github.com
- **Crear Personal Access Token:** https://github.com/settings/tokens

---

¡Listo para desplegar! 🚀

