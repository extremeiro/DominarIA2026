# Changelog

Formato basado en Keep a Changelog. Versionado descrito en `PROJECT_CHARTER.md` §10.

## [No publicado]
### Añadido
- Build local en Windows (2026-12-08): `scripts/build-local.ps1` prepara mermaid-cli 11.16.0 en una caché de usuario, obtiene Symbola del paquete oficial de Debian (`fonts-symbola` 2.60-5, SHA-256 verificado), la expone a MiKTeX solo durante la build mediante `localfonts2.conf` y restaura la configuración al terminar. Nuevo `tools/extraer_fuente_deb.py` con prueba unitaria.
- Capítulo 11 v1.0 (borrador completo, 2026-12-08): cuatro niveles de delegación (Parasuraman, Sheridan y Wickens, 2000), criterios de delegabilidad, encargo con límites e informe, qué no delegar (incluidos RGPD art. 22 y Reglamento (UE) 2024/1689) y riesgos: complacencia, ironías de la automatización (Bainbridge, 1983), errores a escala, deriva y vacío de responsabilidad. Companion: `P-11-001`, `P-11-002`, Figura 11.1, `templates/ficha-delegacion.md` y soluciones.
- Capítulo 10 v1.0 (borrador completo, 2026-12-08): iteración con diagnóstico, debate estructurado frente a la complacencia (Sharma et al., 2024; Du et al., 2024), revisión crítica y premortem (Klein, 2007), preguntas previas y autoevaluación como guía de revisión (Xiong et al., 2024). Companion: `P-10-001` a `P-10-004`, Figura 10.1 y soluciones. Portada del portal actualizada.
- Licencia dual resuelta (2026-12-08): contenido editorial bajo CC BY-NC-ND 4.0 (`LICENSE-CONTENIDO-CC-BY-NC-ND-4.0.txt`) y código bajo MIT (`LICENSE`).
- Portal de trabajo: `.github/workflows/portal.yml` despliega en GitHub Pages el manuscrito de `next` con `mkdocs build --strict`. El hook del portal reescribe los enlaces a recursos del companion (fuera de `manuscript/`) como URL del repositorio, y `mkdocs.yml` declara `repo_url` y el aviso de licencia.
- Vistas previas (pre-release): `vista-previa-2026-12-08` (capítulos 0–9, sustituida) y `vista-previa-caps-00-11` (capítulos 0–11).
- Capítulo 9 v1.0 (borrador completo, 2026-12-08): conocimiento tácito y externalización (Polanyi, Nonaka y Takeuchi), memoria y su revisión, estándares con reglas, prioridad y motivo, plantillas y paquetes de conocimiento (AGENTS.md, Agent Skills), ejemplos anotados y conocimiento corporativo con permisos y sobreexposición (Microsoft 365 Copilot). Companion: `P-09-001` a `P-09-003`, Figura 9.1, `templates/estandar-de-calidad.md` y soluciones.
- Capítulo 8 v1.0 (borrador completo, 2026-12-08): del prompt al contexto (composición, conjunto mínimo relevante, recuperación justo a tiempo, compactación, notas estructuradas y subagentes), brief de seis apartados, fichas de audiencia, filtros de archivos y citas por documento, proyectos y espacios de trabajo (incluidos Copilot Notebooks). Companion: `P-08-001` a `P-08-003`, Figura 8.1, `templates/brief-contexto.md` y soluciones.
- Capítulo 7 v1.0 (borrador completo, 2026-12-08): cinco capacidades y requisitos no funcionales, proceso de selección por caso de uso, panorama de productos 2026 por categorías (revisado 2026-12-08, incluye Gemini Enterprise Agent Platform como sucesora de Vertex AI), límites de las clasificaciones públicas (HELM, Chatbot Arena) y plan de dominio. Companion: `P-07-001`, `P-07-002`, Figura 7.1, `templates/matriz-comparativa-herramientas.md` y soluciones.
- Capítulo 6 v1.0 (borrador completo, 2026-12-08): niveles de confianza de fuentes (A1–C) para el lector, lectura lateral y SIFT, dieta informativa con presupuesto, lectura de documentación oficial y fichas de modelo, caso real AI-900/AI-901 y proyecto ancla. Companion: `P-06-001`, `P-06-002`, Figura 6.1, plantilla de dieta informativa y soluciones. Abre la Parte III.
- Capítulo 5 v1.0 (borrador completo, 2026-12-08): técnicas de razonamiento (few-shot, CoT, autoconsistencia, reflexión, ReAct, PAL), de estructura (XML, JSON, encadenamiento, compresión y expansión, meta-prompting) y de integración (diseño de herramientas y salidas estructuradas). Companion: `P-05-001` a `P-05-005`, Figura 5.1, incidencias ficticias, esquema JSON y soluciones. Cierra la Parte II.
- Capítulo 4 v1.0 (borrador completo, 2026-12-08): seis elementos del prompt (rol, instrucción, contexto y datos, formato, restricciones, criterios de éxito), límites del rol según Zheng et al. (2024) y comportamiento ante falta de información. Companion: `P-04-001`, `P-04-002`, Figura 4.1 y soluciones. `templates/prompt.md` incorpora las etiquetas `[Datos]`, `[Restricciones]` y `[Criterios]`.
- Capítulo 3 v1.0 (borrador completo, 2026-12-08): consumidor y creador, práctica deliberada, pensamiento crítico y sesgo de automatización, IA como compañero y frontera irregular de la productividad. Companion: `P-03-001`, `P-03-002`, Figura 3.1, plantilla de registro de experimentos y soluciones.
- Registro de fuentes `docs/fuentes/registro-fuentes.md` (F01–F51) con niveles de confianza A1–C, regla de validación y estado de verificación (2026-12-08).
- Capítulos 0–2 v1.2 actualizados con el registro de fuentes (2026-12-08): convención de fuentes y formación complementaria (cap. 0); NIST AI 600-1 y principios de IA responsable (cap. 1); ingeniería de contexto, inyección de prompts en herramientas y MCP, flujos frente a agentes y controles OWASP/Microsoft para agentes (cap. 2).
- Exportaciones locales PDF y DOCX actualizadas con las correcciones del manuscrito (2026-11-28); PDF con índice enlazado y paginación. La obra conserva su estado de desarrollo.
- Soluciones y rúbricas para los capítulos 0–2 en `exercises/`, cálculo decimal reproducible y medición real de tokens con tiktoken 0.12.0 y `cl100k_base` (2026-11-28).
- Matriz inicial `docs/rutas/matriz-rutas.md`: tiempos conocidos, pertenencia a rutas y duraciones pendientes, sin presentar subtotales como totales auditados.
- Diagramas en todas las salidas: `tools/diagrams.py` renderiza los `.mmd` a PNG (mermaid-cli) para DOCX/EPUB/HTML/PDF y el hook `tools/mkdocs_hooks.py` los dibuja en el portal; el pie de figura sale de la cabecera `%% Figura X.Y — Título`.
- PDF: iconografía editorial con fuente Symbola (`tools/pandoc/iconos-pdf.lua`) y ajuste de línea en bloques de código y prompts (`tools/pandoc/pdf-header.tex`).
- Acción compuesta `.github/actions/entorno-build` (Pandoc, Tectonic, mermaid-cli, fuentes) compartida por `build` y `publish`.
- Validación: cada `.mmd` debe llevar cabecera de pie de figura; `create_diagram.py` la genera.
- Pruebas unitarias para utilidades, generadores, build y validación de versiones.
- Dependencias reproducibles del portal en `requirements-docs.txt`.
- Estructura companion inicial para los recursos del Capítulo 1.
- v2.0 del repositorio: herramientas propias (`tools/`), CI en tres flujos (validate/build/publish), ficheros de comunidad y release automatizada por tag.
- v1.0: estructura inicial, índice v1.0, guía editorial v1.0, charter, plantillas, stubs y pipeline.

### Cambiado
- Exportaciones sin `--number-sections`: la numeración del manuscrito es manual y se duplicaba ("4.2 02.1 Tokens").
- HTML exportado autocontenido (figuras incrustadas).
- La validación informa del estado editorial real y bloquea la publicación estricta cuando quedan esqueletos.
- La generación exige un motor PDF y deja de aceptar ediciones incompletas como correctas.
- La publicación exige rama `main`, árbol Git limpio, versión válida, etiqueta nueva y resumen explícito.
- Los generadores validan rangos y asignan parte y acto canónicos.
- El Capítulo 0 diferencia los recursos disponibles de los objetivos del companion para la edición 1.0.

### Corregido
- Revisión de contenido (2026-11-28): ejemplo de soporte identificado como hipotético y retirada de la mejora del 65 % sin fuente; matices sobre entrenamiento, clasificación de modelos, tokens, embeddings, RAG, atención causal, estado conversacional y MCP. Prompts sincronizados con el manuscrito.
- Capítulo 0: inicio sin Git, instrucciones de clonación, soluciones y carácter provisional de las duraciones. Transiciones de los capítulos 0–2 visibles en el texto.
- Capítulos 3–31 y generador alineados con las secciones del índice v1.0. El índice permanece sin cambios; la guía aclara que sus apartados temáticos y el cierre de la sección 4 prevalecen sobre la lista genérica del roadmap.
- Guía editorial v1.1: matriz de rutas como tabla Markdown versionada, en lugar de hoja de cálculo, y prioridad del cierre de la sección 4; aclaración documentada en la sección 9, conservando el nombre del archivo normativo.
- Charter: recuento explícito de 32 capítulos (0–31), Parte 0 y Partes I–X.
- CI: el instalador de Tectonic dejaba el binario fuera del `PATH`.
- Caps. 1–2: correcciones de revisión técnica (MCP Streamable HTTP y gobernanza, tokenizadores, Tiktoken, referencias cruzadas y documentación oficial).
