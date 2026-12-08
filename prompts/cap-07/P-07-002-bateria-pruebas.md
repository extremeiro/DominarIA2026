---
id: P-07-002
capitulo: 07
titulo: "Batería de pruebas para comparar herramientas con tareas propias"
herramienta: "genérico"
version: 1.0
---

## Contexto
Diseñar seis tareas representativas de un caso de uso, con criterios y escala de puntuación, para evaluar varias herramientas con las mismas pruebas.

## Prompt
```prompt
[Rol] Diseñas evaluaciones prácticas de herramientas de IA.

[Instrucción] Propón una batería de 6 tareas de prueba para comparar herramientas en el caso de uso delimitado abajo.

[Datos]
"""
[Describe el caso de uso y pega la ficha de requisitos obtenida con P-07-001]
"""

[Formato] Para cada tarea: enunciado listo para usar (con datos ficticios incluidos), capacidad que pone a prueba, criterio de éxito comprobable y escala de puntuación de 0 a 2 con la descripción de cada nivel.

[Restricciones] Las tareas deben parecerse al trabajo real descrito, no a ejercicios genéricos. Incluye al menos una tarea en la que la respuesta correcta sea reconocer que falta información. No uses datos reales de personas ni de organizaciones.
```

## Resultado comentado
Revisa y corrige la batería antes de usarla: los criterios deben poder aplicarse sin interpretar intenciones. Guarda la versión final para reutilizarla en cada reevaluación. Resultados: `templates/matriz-comparativa-herramientas.md`.
