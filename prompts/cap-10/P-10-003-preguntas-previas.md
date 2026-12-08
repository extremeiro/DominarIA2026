---
id: P-10-003
capitulo: 10
titulo: "Preguntas previas antes de empezar una tarea"
herramienta: "genérico"
version: 1.0
---

## Contexto
Hacer que el modelo pregunte lo que necesita antes de empezar, ordenado por impacto, mostrando el supuesto que haría si no se responde.

## Prompt
```prompt
[Instrucción] Antes de empezar la tarea descrita abajo, hazme las preguntas que necesites para hacerla bien. No empieces la tarea hasta que las responda.

[Tarea]
"""
[Describe la tarea y el contexto que ya tienes]
"""

[Formato] Un máximo de cinco preguntas, ordenadas por impacto en el resultado. Para cada una, indica qué supuesto harías si no la respondo.

[Restricciones] Pregunta solo lo que cambie el resultado de forma significativa. No preguntes lo que ya consta en la descripción.
```

## Resultado comentado
Responde solo las preguntas cuyo supuesto no te convenza. Si la tarea forma parte de un proyecto, incorpora las respuestas al *brief* (Capítulo 8).
