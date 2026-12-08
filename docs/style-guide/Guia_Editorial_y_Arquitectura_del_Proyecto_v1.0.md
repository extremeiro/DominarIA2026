# Guía Editorial y Arquitectura del Proyecto
## Dominar la Inteligencia Artificial en 2026

> Documento de gobernanza editorial (v1.1; se conserva la ruta histórica v1.0)
> El índice del libro queda congelado en v1.0. Este documento evoluciona de forma independiente.

---

# 1. Propósito y ámbito

Este documento define las normas de estilo, plantillas, estándares y convenciones que rigen la escritura de todos los capítulos, laboratorios y materiales del proyecto. Ningún capítulo se redacta sin cumplir esta guía. El objetivo es que una obra de varios cientos de páginas, escrita a lo largo de meses, mantenga una presentación uniforme y profesional.

**Principio rector:** el libro se trata como un producto de software — arquitectura estable (índice v1.0), guía de estilo versionada, material vivo en repositorio, y control de cambios documentado.

---

# 2. Hilo narrativo

El libro cuenta una progresión, no 31 capítulos independientes. Cinco actos:

| Acto | Capítulos | Verbo | Transformación del lector |
|---|---|---|---|
| I | 1–5 | **Comprender** | Sabe qué es un LLM y cómo hablarle |
| II | 6–15 | **Trabajar** | Domina las 10 competencias |
| III | 16–18 | **Organizar** | Construye su sistema personal |
| IV | 19–27 + Labs | **Aplicar** | Especializa y sistematiza con patrones |
| V | 28–31 | **Gobernar** | Gestiona riesgo y anticipa el futuro |

Reglas del hilo:
- Cada capítulo abre conectando con el anterior (1–2 frases) y cierra anticipando el siguiente.
- Cada acto abre con una página de transición que sitúa al lector en el mapa.
- El **mapa de competencias** (sección 3) aparece al inicio del libro y se repite al inicio de cada acto con la posición actual resaltada.

---

# 3. Mapa de competencias

```
Comprender ──► Comunicarse ──► Organizar contexto ──► Automatizar ──► Especializar ──► Gobernar
  (1–3)          (4–5)             (6–10, 16–18)        (11–14)          (19–27)        (15, 28–31)
```

El mapa se materializa como diagrama a doble página al inicio del libro, con referencia cruzada capítulo → competencia. Cada ficha de capítulo declara qué nodos del mapa desarrolla.

---

# 4. Ficha normalizada de capítulo

## 4.1 Apertura (obligatoria, formato tabla)

| Campo | Contenido |
|---|---|
| 🎯 Objetivos | 3–5, verbos medibles (Bloom): identificar, aplicar, construir, evaluar |
| ⏱ Duración estimada | Horas de lectura + práctica. **Debe cuadrar con la matriz de rutas (sección 9)** |
| 📊 Nivel | Básico / Intermedio / Avanzado |
| 📋 Requisitos previos | Capítulos y conocimientos necesarios |
| 🧭 Competencias desarrolladas | Referencia al mapa (sección 3) |
| 🛠 Herramientas utilizadas | Con versión cuando aplique |
| 📦 Recursos descargables | Ruta en el repositorio companion |

## 4.2 Cierre (obligatorio, en este orden)

1. 📝 Resumen (máx. 1 página, puntos clave)
2. ⚠ Errores frecuentes (3–7, formato problema → causa → corrección)
3. 💡 Buenas prácticas (lista accionable)
4. ✏ Ejercicios (mín. 3, con solución en el repositorio)
5. 🧪 Laboratorio relacionado (si aplica)
6. 📚 Bibliografía
7. 📖 Documentación oficial (solo URLs canónicas de fabricante)

---

# 5. Sistema de iconografía

| Icono | Uso |
|---|---|
| 📘 | Concepto |
| 💡 | Consejo |
| ⚠ | Error frecuente / advertencia |
| 🔍 | Caso real |
| 🧪 | Laboratorio |
| 📖 | Referencia oficial |
| 📝 | Resumen |
| 🎯 | Objetivo |
| 🔗 | Recurso externo / repositorio |

**Norma de producción:** los emojis renderizan de forma inconsistente en impresión y PDF profesional. Se definen por tanto **dos capas**: la semántica (esta tabla, estable) y la visual (emoji en versión digital; icono vectorial monocromo equivalente en versión impresa, definido en la plantilla de maquetación). Los manuscritos usan siempre el emoji; la sustitución es responsabilidad de la fase de maquetación.

Máximo un icono por bloque. Los iconos marcan bloques destacados, nunca texto corrido.

---

# 6. Estándar de diagramas

- **Fuente única:** todos los diagramas se crean como código (Mermaid preferente; draw.io para arquitecturas complejas) y viven en el repositorio companion (`/diagramas`), versionados junto al capítulo.
- **Seis tipos normalizados**, cada uno con plantilla propia en el repositorio:
  1. Arquitectura (componentes y relaciones)
  2. Flujo (secuencia temporal)
  3. Proceso (actividades y decisiones)
  4. Decisión (árbol o matriz)
  5. Ciclo de vida (estados)
  6. Comparación (tabla visual o cuadrante)
- Paleta monocroma + un color de acento. Sin degradados ni sombras. Tipografía del diagrama = tipografía de código del libro.
- Todo diagrama lleva numeración (Figura X.Y), título y una frase de lectura ("Este diagrama muestra…").

---

# 7. Plantilla estándar de laboratorio

Los 7 laboratorios siguen exactamente esta estructura, sin excepciones:

1. 🎯 Objetivo
2. Escenario (contexto realista, 1 párrafo)
3. Conocimientos previos (capítulos requeridos)
4. ⏱ Tiempo estimado
5. Material (herramientas, cuentas, ficheros del repositorio)
6. Pasos numerados (Paso 1…N; cada paso: acción → resultado esperado intermedio → captura si aplica)
7. Resultado esperado final (criterio verificable)
8. Variantes (mismo laboratorio con otra herramienta o alcance)
9. Ampliaciones (retos opcionales sin solución guiada)
10. Conclusiones (qué competencias se han ejercitado, enlace al mapa)

El código y los ficheros de cada laboratorio viven en `/labs/lab-0N` del repositorio, con README propio.

---

# 8. Convenciones de escritura

## 8.1 Tipografía y encabezados
- Máximo 3 niveles de encabezado dentro de un capítulo (X.Y.Z). Nunca H4.
- Párrafos de 3–5 líneas. Frases directas, voz activa, segunda persona ("configuras", no "se configura").
- Términos en inglés asentados (prompt, token, workflow) se mantienen en inglés, en cursiva solo en su primera aparición por capítulo, donde se definen o se remite al glosario.

## 8.2 Formato de prompts
- Bloque de código con etiqueta `prompt`, precedido de contexto (qué se busca) y seguido del resultado comentado.
- Prompts largos: estructura anotada por secciones (rol / contexto / instrucción / formato), coherente con el Capítulo 4.
- Todo prompt del libro existe también en el repositorio con identificador único (`P-XX-NNN`: capítulo + secuencia), citado en el libro.

## 8.3 Ejemplos y código
- Código en bloques con lenguaje declarado. Salidas de consola en bloques separados.
- Los ejemplos son reproducibles: versión de herramienta declarada y ficheros de partida en el repositorio.

## 8.4 Tablas
- Máximo 5 columnas en formato libro. Cabecera siempre. Una idea por celda.

## 8.5 Capturas de pantalla
- Solo cuando el texto no baste. Tema claro, ventana recortada al área relevante, anotaciones con el color de acento único.
- Nombre de fichero: `cap-XX-fig-YY.png`. Fuente editable conservada en el repositorio.
- Regla de obsolescencia: preferir descripciones de flujo ("Configuración → Seguridad → …") sobre capturas cuando la interfaz cambie con frecuencia.

## 8.6 Referencias
- Documentación oficial: URL canónica del fabricante, con fecha de consulta.
- Bibliografía: formato autor–año. Sin enlaces acortados. Sin fuentes que no puedan verificarse.

---

# 9. Matriz rutas × capítulos

Las duraciones estimadas por capítulo (ficha 4.1) alimentan la tabla versionada `docs/rutas/matriz-rutas.md`. **Restricción de coherencia:** antes de publicar, la suma de capítulos y laboratorios elegidos debe cuadrar con la duración de su ruta (20 / 60 / 120 h), o debe corregirse la estimación. Durante la redacción se muestran los tiempos conocidos y los pendientes por separado; un subtotal incompleto nunca se presenta como duración total auditada. Al actualizar una ficha, se actualiza la matriz. Los tiempos de ficha son estimaciones hasta que se contrasten mediante práctica de lectores.

Nota de versión 1.1 (2026-11-28): se conserva el nombre de archivo normativo para no romper referencias. Esta aclaración registra la matriz como tabla Markdown revisable con Git en lugar de una hoja de cálculo y explicita la prioridad del cierre de la sección 4. No cambia el índice ni da por auditadas rutas incompletas.

| Ruta | Capítulos incluidos (esqueleto inicial) |
|---|---|
| Rápida (20 h) | 0, 1–5, 8, 10, 12 + 1 laboratorio |
| Profesional (60 h) | 0–18, 19 o especialización propia, 27, 28 + 2 laboratorios |
| Experto (120 h) | Libro completo + 7 laboratorios |
| Empresa | 0–5, 8, 11–15, 26, 28–30 |
| Ciberseguridad | 0–15, 25, 27, 28–30 + Lab 3 |
| Desarrollo | 0–18, 20, 27 + Labs 2 y 7 |

*(Esqueleto orientativo — se ajusta cuando existan duraciones reales por capítulo.)*

---

# 10. Versionado y control de cambios

- **Índice del libro:** congelado en v1.0. Solo cambia por decisión documentada en este apartado (changelog).
- **Contenido:** cada capítulo lleva su propio estado — `borrador → revisión técnica → revisión editorial → final` — registrado en una tabla de seguimiento en el repositorio.
- **Guía editorial (este documento):** versionado semántico. Cambios de normas → versión menor; cambios que obliguen a retocar capítulos ya escritos → versión mayor, con lista de capítulos afectados.
- **Repositorio companion:** rama `main` estable alineada con la edición publicada; rama `next` para material de la siguiente edición.

---

# 11. Checklist de calidad por capítulo

Antes de marcar un capítulo como `final`:

- [ ] Ficha de apertura completa y duración registrada en la matriz de rutas
- [ ] Conexión narrativa con capítulo anterior y siguiente
- [ ] Apartados temáticos conforme al índice; apertura y cierre en el orden de la sección 4. El roadmap enumera tipos de contenido, no sustituye ese orden.
- [ ] Todos los prompts con identificador y presentes en el repositorio
- [ ] Diagramas con fuente en el repositorio y numeración correcta
- [ ] Ejercicios con solución publicada
- [ ] Referencias verificadas (URLs activas, fecha de consulta)
- [ ] Iconografía conforme a la sección 5
- [ ] Revisión técnica por par (para capítulos 13, 14, 25, 28–30: revisión especializada)
- [ ] Sin duplicar contenido de otro capítulo: si un tema ya existe, referencia cruzada
