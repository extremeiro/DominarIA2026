# Changelog

Formato basado en Keep a Changelog. Versionado descrito en `PROJECT_CHARTER.md` §10.

## [No publicado]
### Añadido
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
- CI: el instalador de Tectonic dejaba el binario fuera del `PATH`.
- Caps. 1–2: correcciones de revisión técnica (MCP Streamable HTTP y gobernanza, tokenizadores, Tiktoken, referencias cruzadas y documentación oficial).
