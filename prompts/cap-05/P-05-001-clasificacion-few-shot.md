---
id: P-05-001
capitulo: 05
titulo: "Clasificación de incidencias con ejemplos (few-shot)"
herramienta: "genérico"
version: 1.0
---

## Contexto
Clasificar incidencias de soporte ficticias en cuatro categorías con un ejemplo por categoría. Para medir el efecto de los ejemplos, compáralo con la versión *zero-shot* (mismo texto sin el bloque `[Ejemplos]`).

## Prompt
```prompt
[Instrucción] Clasifica la incidencia delimitada al final en una de estas categorías: FACTURACIÓN, ACCESO, TÉCNICA, OTRO. Responde solo con la categoría.

[Ejemplos]
Incidencia: "Me habéis cobrado dos veces la cuota de marzo."
Categoría: FACTURACIÓN

Incidencia: "No puedo entrar, dice que mi contraseña ha caducado."
Categoría: ACCESO

Incidencia: "La aplicación se cierra al exportar a PDF."
Categoría: TÉCNICA

Incidencia: "¿Tenéis oficina en Valencia?"
Categoría: OTRO

[Datos]
Incidencia: """[Pega aquí la incidencia a clasificar]"""
```

## Resultado comentado
La respuesta debe ser una sola palabra de la lista. Mide aciertos sobre `exercises/cap-05/tickets.md` con y sin ejemplos; un acierto aislado no demuestra nada. Los ejemplos están equilibrados (uno por categoría) para no sesgar la distribución.
