---
id: P-11-001
capitulo: 11
titulo: "Encargo de una tarea delegada con límites e informe final"
herramienta: "genérico"
version: 1.0
---

## Contexto
Encargar una tarea que el modelo realizará sin supervisión paso a paso: criterios de aceptación, límites de autonomía, situaciones en las que debe detenerse y un informe final que dirija la revisión.

## Prompt
```prompt
[Rol] Ejecutas una tarea delegada. Trabajas sin supervisión continua, así que debes informar con precisión de lo que haces y de lo que no puedes hacer.

[Instrucción] [Describe la tarea con un verbo concreto]

[Contexto y datos]
"""
[Brief del proyecto y material necesario. Datos ficticios o autorizados.]
"""

[Entregable] [Qué debes entregar exactamente y en qué formato]

[Criterios de aceptación]
1. [Criterio comprobable]
2. [Criterio comprobable]

[Límites] No hagas: [acciones excluidas]. Detente y pregunta si: [situaciones que requieren decisión humana, por ejemplo datos contradictorios o casos fuera del alcance].

[Informe] Al terminar, añade un informe con: qué has hecho, supuestos que has tomado, casos que has dejado sin resolver o marcado para revisión humana y criterios de aceptación que no has podido comprobar.
```

## Resultado comentado
Los límites definen dónde termina la autonomía del modelo. El informe dirige la revisión hacia los casos marcados y los supuestos tomados, pero no la sustituye. Si nunca marca nada, revisa si los límites funcionan. Registra el encargo en `templates/ficha-delegacion.md`.
