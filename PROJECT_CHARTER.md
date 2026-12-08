# Project Charter
## Dominar la Inteligencia Artificial en 2026
### De usuario a arquitecto de soluciones basadas en IA

| Campo | Valor |
|---|---|
| Estado | Arquitectura congelada (v1.0) — Fase 2 en curso |
| Documentos normativos | `docs/indice/` (Índice v1.0) · `docs/style-guide/` (Guía Editorial v1.1) |
| Formato fuente | Markdown (fuente única) |
| Repositorio | Este repositorio (`main` estable · `next` próxima edición) |

---

## 1. Visión

Desarrollar una obra técnica de referencia sobre Inteligencia Artificial aplicada, orientada a profesionales, empresas y arquitectos de soluciones, mantenida mediante un repositorio versionado y un proceso editorial equivalente al ciclo de vida de un producto software: arquitectura estable, guía normativa, pipeline de publicación automatizado y control de calidad por entregable.

## 2. Objetivos

1. Publicar la edición 1.0 del libro (32 capítulos numerados del 0 al 31, Parte 0 y Partes I–X, 7 laboratorios y apéndices) conforme al Índice v1.0.
2. Mantener el 100 % del contenido bajo la Guía Editorial (ficha de capítulo, iconografía, diagramas como código, plantilla de laboratorio).
3. Publicar el repositorio companion (prompts, plantillas, código de laboratorios, diagramas fuente) sincronizado con el libro.
4. Generar automáticamente HTML, PDF, DOCX y EPUB desde la fuente Markdown.
5. Garantizar mantenibilidad plurianual: nueva edición = rama `next` + secciones marcadas como actualizables.

## 3. Alcance

**Incluye como objetivo de la edición 1.0:** manuscrito completo, laboratorios, biblioteca de prompts (500+), plantillas (100+), diagramas fuente, portal web y pipeline de publicación. El estado efectivo de cada entregable se registra en `docs/backlog.md`.
**Excluye (edición 1.0):** traducciones, versión audiolibro, cursos derivados.

## 4. Entregables

| # | Entregable | Ubicación |
|---|---|---|
| 1 | Libro (manuscrito) | `manuscript/` |
| 2 | Guía Editorial (normativa) | `docs/style-guide/` |
| 3 | Companion: prompts, plantillas, labs, diagramas | `prompts/` `templates/` `labs/` `diagrams/` |
| 4 | Portal web + exportaciones HTML/PDF/DOCX/EPUB | `website/` `exports/` (generados) |

## 5. Arquitectura documental

```mermaid
flowchart TD
    A[Índice v1.0 — congelado] --> B[Guía Editorial y Arquitectura]
    B --> C[Desarrollo de capítulos]
    C --> D[Diagramas]
    C --> E[Laboratorios]
    C --> F[Companion]
    D --> G[Publicación]
    E --> G
    F --> G
```

Jerarquía normativa: el Índice define **qué** se escribe; la Guía Editorial define **cómo**; este Charter define **cuándo y con qué proceso**. En caso de conflicto: Guía Editorial > Charter > criterio del autor, documentando la discrepancia en `docs/changelog.md`.

## 6. Metodología — flujo por capítulo

`Backlog → Investigación → Diseño → Redacción → Revisión técnica → Revisión editorial → Diagramas → Ejercicios → Laboratorio (si aplica) → Publicación`

Cada capítulo es un entregable independiente con estado propio (`docs/backlog.md`). Un capítulo entra en `Publicado` solo si supera el checklist de calidad de la Guía Editorial (sección 11).

## 7. Roadmap

| Fase | Contenido | Estado |
|---|---|---|
| 1 — Arquitectura | Índice v1.0, Guía Editorial v1.0, arquitectura documental, roadmap, repositorio | ✅ Completada |
| 2 — Fundamentos | Prólogo, Cap. 0, Caps. 1–5 | 🔄 En curso |
| 3 — Competencias | Caps. 6–15 | ⏳ |
| 4 — Sistema Personal | Caps. 16–18 | ⏳ |
| 5 — Especialización | Caps. 19–27 | ⏳ |
| 6 — Riesgos | Caps. 28–31 | ⏳ |
| 7 — Companion | Prompts, código, laboratorios, diagramas, plantillas | ⏳ (transversal) |
| 8 — Publicación | Edición 1.0 (todas las salidas) | ⏳ |

## 8. Backlog inicial

| ID | Entregable | Prioridad |
|---|---|---|
| B001 | Prólogo | Alta |
| B002 | Capítulo 0 | Alta |
| B003 | Capítulo 1 | Alta |
| B004 | Capítulo 2 | Alta |
| B005 | Capítulo 3 | Alta |
| B006 | Capítulo 4 | Alta |
| B007 | Capítulo 5 | Alta |
| B008 | Diagramas Parte I | Media |
| B009 | Laboratorio 1 | Media |
| B010 | Companion inicial | Media |

Backlog completo y estados: `docs/backlog.md`.

## 9. Criterios de calidad (Definition of Done)

Un capítulo se considera completado cuando:
1. Cumple la estructura de la Guía Editorial (ficha de apertura y cierre completos).
2. Ha superado revisión técnica y editorial.
3. Sus diagramas están versionados como código en `diagrams/`.
4. Sus ejemplos son reproducibles (versiones declaradas, ficheros en el repositorio).
5. Incluye ejercicios con solución y, cuando corresponde, laboratorio asociado.
6. Cita documentación oficial y bibliografía verificable.
7. Sus recursos (prompts `P-XX-NNN`, plantillas, imágenes) están integrados en el companion.
8. Su duración estimada está registrada en la matriz rutas × capítulos.

## 10. Versionado

- **Índice:** v1.x — solo cambia por ampliación estructural excepcional, documentada en changelog.
- **Guía Editorial:** versionado semántico (menor = nueva norma; mayor = norma que obliga a retocar capítulos publicados).
- **Capítulos:** `Borrador → Revisión técnica → Revisión editorial → Publicado`.
- **Repositorio:** `main` (edición publicada) · `next` (próxima edición). Tags `edicion-1.0`, `edicion-1.1`…

## 11. Riesgos principales

| Riesgo | Mitigación |
|---|---|
| Obsolescencia de secciones de producto | Secciones marcadas *actualizables* + material vivo en companion, no en libro |
| Deriva de alcance | Índice congelado; cambios solo por changelog |
| Inconsistencia de estilo a lo largo de meses | Guía Editorial obligatoria + checklist DoD + plantillas |
| Bloqueo por perfeccionismo | Estados por capítulo; publicar por fases, no todo a la vez |

## 12. Herramientas

Markdown (fuente única) · Git/GitHub · Mermaid y draw.io (diagramas) · Pandoc (DOCX/PDF/EPUB) · MkDocs Material (portal web) · GitHub Actions (build y publicación).
