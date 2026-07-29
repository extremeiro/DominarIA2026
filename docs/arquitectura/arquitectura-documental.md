# Arquitectura documental

```mermaid
flowchart TD
    A[Índice v1.0 — congelado] --> B[Guía Editorial y Arquitectura]
    B --> C[Desarrollo de capítulos]
    C --> D[Diagramas]
    C --> E[Laboratorios]
    C --> F[Companion]
    D --> G[Publicación: HTML · PDF · DOCX · EPUB]
    E --> G
    F --> G
```

- El Índice define **qué** se escribe (contenido y orden).
- La Guía Editorial define **cómo** (estilo, plantillas, calidad).
- El Project Charter define **cuándo y con qué proceso** (fases, backlog, DoD).
- Conflictos: Guía Editorial > Charter > criterio del autor, documentados en changelog.
