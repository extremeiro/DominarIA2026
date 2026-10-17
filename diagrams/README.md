# Diagramas

Fuente única en código (Mermaid preferente; draw.io para arquitecturas complejas).
- Nomenclatura: `cap-XX-fig-YY-slug.mmd`
- Seis tipos normalizados en `plantillas/` — no crear tipos nuevos sin actualizar la Guía Editorial.
- Paleta monocroma + un acento. Numeración Figura X.Y y frase de lectura en el manuscrito.

## Cómo se publican

- **Cabecera obligatoria:** la primera línea es `%% Figura X.Y — Título`; es el pie de figura en todas las salidas (`validate_book.py` lo exige). `create_diagram.py` la genera.
- **Referencia en el manuscrito:** la ruta entre comillas invertidas en una línea propia, precedida de la frase "**Figura X.Y** … Este diagrama muestra…":

  ```
  `diagrams/cap-02-fig-01-pipeline-llm.mmd`
  ```
- **Exportables (DOCX/EPUB/HTML/PDF):** `tools/build_book.py` renderiza cada `.mmd` a PNG con mermaid-cli (`build/figures/`, con caché) y sustituye la referencia por la figura con su pie.
- **Portal MkDocs:** el hook `tools/mkdocs_hooks.py` sustituye la referencia por un bloque ```` ```mermaid ```` que se dibuja en el navegador.
- **Requisito local:** `npm install -g @mermaid-js/mermaid-cli`. Si Chromium no arranca en tu entorno, define `MMDC_PUPPETEER_CONFIG` con un JSON de Puppeteer (p. ej. `{"args":["--no-sandbox"]}`).
