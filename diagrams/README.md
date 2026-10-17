# Diagramas

Fuente única en código (Mermaid preferente; draw.io para arquitecturas complejas).
- Nomenclatura: `cap-XX-fig-YY-slug.mmd`
- Seis tipos normalizados en `plantillas/` — no crear tipos nuevos sin actualizar la Guía Editorial.
- Paleta monocroma + un acento. Numeración Figura X.Y y frase de lectura en el manuscrito.

## Estilo visual (tema común)

El tema vive en `estilo/mermaid.json` y se aplica automáticamente a todas las
salidas (exportables y portal). **No uses `style`, `classDef` ni colores dentro
de los `.mmd`**: solo estas tres clases semánticas.

| Clase | Uso | Aspecto |
|---|---|---|
| *(ninguna)* | nodo normal | blanco, borde gris oscuro |
| `acento` | **un único** elemento protagonista por figura | relleno azul `#0B5CAD`, texto blanco |
| `salida` | resultado o producto final | blanco, borde y texto en acento |
| `suave` | contexto, etapas previas, elementos externos | gris claro |

```
class TR acento
class OUT salida
class A,B,C suave
```

Reglas de composición:
- Etiquetas: `<b>Título</b><br/>detalle` (1–2 líneas de detalle, ≤ 30 caracteres por línea).
- Ancho natural ≤ ~1.000 px: el diagrama se imprime a ancho de página y el texto debe seguir legible. Si un flujo tiene más de 4–5 pasos, usa `flowchart TB`.
- Agrupa con `subgraph` solo cuando el grupo aporta significado (p. ej. «Modelo»); el título del grupo se muestra en versalitas.
- Tipografía: la del código del libro (DejaVu Sans Mono), sin degradados ni sombras (Guía Editorial §6).

## Cómo se publican

- **Cabecera obligatoria:** la primera línea es `%% Figura X.Y — Título`; es el pie de figura en todas las salidas (`validate_book.py` lo exige). `create_diagram.py` la genera.
- **Referencia en el manuscrito:** la ruta entre comillas invertidas en una línea propia, precedida de la frase "**Figura X.Y** … Este diagrama muestra…":

  ```
  `diagrams/cap-02-fig-01-pipeline-llm.mmd`
  ```
- **Exportables (DOCX/EPUB/HTML/PDF):** `tools/build_book.py` renderiza cada `.mmd` a PNG con mermaid-cli (`build/figures/`, con caché) y sustituye la referencia por la figura con su pie.
- **Portal MkDocs:** el hook `tools/mkdocs_hooks.py` sustituye la referencia por un bloque ```` ```mermaid ```` que se dibuja en el navegador.
- **Requisito local:** `npm install -g @mermaid-js/mermaid-cli`. Si Chromium no arranca en tu entorno, define `MMDC_PUPPETEER_CONFIG` con un JSON de Puppeteer (p. ej. `{"args":["--no-sandbox"]}`).
