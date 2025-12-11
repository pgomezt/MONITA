# Índice de Capítulos Generados

Este documento proporciona un resumen de los capítulos generados para el TFM y cómo integrarlos en el documento principal.

## Archivos Generados

### 1. Capítulo X - Identificación de Requisitos
**Archivo**: `Capitulo_X_Identificacion_Requisitos.md`

**Contenido**:
- X.1. Introducción
- X.2. Identificación del Problema
  - X.2.1. Problema Principal
  - X.2.2. Oportunidad de Automatización
- X.3. Contexto de Uso y Funcionamiento
  - X.3.1. Usuarios Objetivo
  - X.3.2. Escenario de Uso Típico
  - X.3.3. Características del Dominio
- X.4. Trabajo Previo y Fundamentación
  - X.4.1. Modelo de Deep Learning Pre-existente
  - X.4.2. Base de Datos de Medidas Ambientales
  - X.4.3. Umbrales Optimizados
- X.5. Requisitos Funcionales (RF1-RF6)
- X.6. Requisitos No Funcionales (RNF1-RNF5)
- X.7. Participación de Expertos en el Dominio
- X.8. Resumen

**Longitud aproximada**: ~8-10 páginas

### 2. Capítulo Y - Descripción de la Herramienta Software
**Archivo**: `Capitulo_Y_Descripcion_Herramienta_Software.md`

**Contenido**:
- Y.1. Introducción
- Y.2. Proceso de Desarrollo
  - Y.2.1. Metodología
  - Y.2.2. Fases del Proceso de Desarrollo (5 fases)
  - Y.2.3. Tecnologías Utilizadas
- Y.3. Arquitectura del Sistema
  - Y.3.1. Arquitectura General
  - Y.3.2. Componentes Principales
  - Y.3.3. Flujo de Datos
  - Y.3.4. Integración con el Modelo
- Y.4. Descripción de la Interfaz de Usuario
  - Y.4.1. Página Principal
  - Y.4.2. Flujo de Interacción
  - Y.4.3. Características de Usabilidad
- Y.5. Detalles Técnicos de Implementación
  - Y.5.1. Manejo del Modelo
  - Y.5.2. Enriquecimiento de Resultados
  - Y.5.3. Validación y Manejo de Errores
  - Y.5.4. Optimizaciones
- Y.6. Configuración y Despliegue
- Y.7. Resumen

**Longitud aproximada**: ~12-15 páginas

### 3. Diagramas y Guía de Capturas
**Archivo**: `Diagramas_y_Capturas.md`

**Contenido**:
- 5 diagramas en formato Mermaid:
  1. Arquitectura General del Sistema
  2. Flujo de Procesamiento de una Petición
  3. Estructura de Componentes del Backend
  4. Flujo de Carga del Modelo al Inicio
  5. Proceso de Enriquecimiento de Resultados
- Guía detallada de 10 capturas de pantalla recomendadas con descripciones

## Cómo Integrar en el Documento del TFM

### Paso 1: Decidir la Numeración
Los capítulos están marcados como "Capítulo X" y "Capítulo Y" para que puedas decidir:
- En qué posición del documento van (antes o después de otros capítulos)
- Qué números de capítulo asignarles

**Sugerencia de ubicación**:
- **Capítulo X (Requisitos)**: Debería ir después de los capítulos de fundamentación teórica y antes del desarrollo/implementación
- **Capítulo Y (Descripción Software)**: Debería ir después del capítulo de requisitos y antes de resultados/evaluación

### Paso 2: Copiar el Contenido
1. Abre el documento Word del TFM
2. Copia el contenido de cada capítulo desde los archivos Markdown
3. Ajusta el formato según el estilo del documento (fuentes, espaciado, etc.)

### Paso 3: Integrar Diagramas
Los diagramas están en formato Mermaid. Tienes varias opciones:

**Opción A - Usar Mermaid directamente**:
- Si Word soporta Mermaid (algunas versiones recientes con extensiones)
- O usar herramientas online como mermaid.live para generar imágenes PNG/SVG

**Opción B - Convertir a imágenes**:
1. Visita https://mermaid.live
2. Pega el código Mermaid
3. Exporta como PNG o SVG
4. Inserta la imagen en Word

**Opción C - Recrear en otra herramienta**:
- Usar draw.io, Lucidchart, o Visio para recrear los diagramas
- Los diagramas están documentados textualmente en el capítulo Y

### Paso 4: Agregar Capturas de Pantalla
1. Sigue la guía en `Diagramas_y_Capturas.md`
2. Toma las capturas de pantalla recomendadas
3. Insértalas en el documento con las referencias sugeridas (Figura Y.1, Y.2, etc.)
4. Asegúrate de que las capturas sean de alta calidad y legibles

### Paso 5: Ajustar Referencias
- Actualiza las referencias cruzadas en el documento
- Asegúrate de que la numeración de figuras sea consistente
- Verifica que las referencias a otros capítulos sean correctas

## Personalizaciones Recomendadas

### Para el Capítulo X (Requisitos):
- **Sección X.7**: Si tuviste participación directa de expertos durante el desarrollo, agrega detalles específicos (nombres, reuniones, validaciones)
- **Sección X.5 y X.6**: Si identificaste requisitos adicionales durante el desarrollo, agrégalos
- **Sección X.4**: Si hay más detalles sobre el entrenamiento del modelo o la creación de la base de datos, inclúyelos

### Para el Capítulo Y (Descripción Software):
- **Sección Y.2.2**: Si tienes fechas específicas de las fases, agrégalas
- **Sección Y.4**: Las capturas de pantalla reales reemplazarán las descripciones
- **Sección Y.5**: Si implementaste optimizaciones adicionales, documéntalas
- **Sección Y.6**: Si tienes procedimientos de despliegue específicos (Docker, cloud, etc.), agrégalos

## Notas Importantes

1. **Validación experta**: Ambos capítulos mencionan que los resultados requieren validación experta. Esto es importante mantenerlo en el documento final.

2. **Consistencia**: Asegúrate de que la terminología y los nombres de componentes sean consistentes con el resto del documento.

3. **Referencias al modelo**: Los capítulos asumen que el modelo fue entrenado previamente. Si hay un capítulo sobre el entrenamiento del modelo, haz referencias cruzadas apropiadas.

4. **Versión**: Los capítulos mencionan "v2.0 Beta". Ajusta según la versión final del documento.

5. **Rutas y configuraciones**: Las rutas específicas (como `C:\Users\paulo\...`) pueden ser genéricas o ajustadas según el contexto del documento.

## Próximos Pasos

1. ✅ Revisar el contenido de ambos capítulos
2. ✅ Decidir la numeración y ubicación en el documento
3. ✅ Tomar las capturas de pantalla siguiendo la guía
4. ✅ Convertir los diagramas Mermaid a imágenes
5. ✅ Integrar todo en el documento Word
6. ✅ Revisar coherencia y referencias cruzadas
7. ✅ Ajustar formato según el estilo del TFM

## Preguntas Frecuentes

**P: ¿Puedo modificar el contenido?**
R: Sí, estos capítulos son una base. Personalízalos según tu experiencia real y el contexto específico de tu TFM.

**P: ¿Los diagramas son obligatorios?**
R: No, pero ayudan mucho a la comprensión. Incluye al menos los diagramas de arquitectura y flujo de datos.

**P: ¿Necesito todas las capturas de pantalla?**
R: No, pero se recomiendan al menos las capturas 1, 2, 4 y 7 (interfaz inicial, con texto, resultados, y errores).

**P: ¿Cómo cito el código?**
R: Puedes hacer referencias al código usando el formato estándar de tu universidad, o simplemente mencionar los archivos principales (app.py, model_utils.py, etc.).

---

**Fecha de generación**: Noviembre 2025  
**Versión de la aplicación**: 2.0 Beta  
**Autor**: Generado mediante ingeniería inversa del código de MONITA

