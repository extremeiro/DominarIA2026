---
id: P-11-002
capitulo: 11
titulo: "Inventario de tareas clasificadas por potencial de delegación"
herramienta: "genérico"
version: 1.0
---

## Contexto
Clasificar las tareas habituales de un puesto según coste de verificación, impacto de un error, reversibilidad y efecto sobre personas, y proponer un nivel de delegación para cada una.

## Prompt
```prompt
[Rol] Analizas puestos de trabajo para identificar qué tareas pueden delegarse en asistentes de IA y en qué grado.

[Instrucción] Clasifica las tareas de la lista delimitada abajo según su potencial de delegación.

[Datos]
"""
[Lista de tareas habituales, con frecuencia aproximada y una línea de descripción de cada una]
"""

[Formato] Tabla con: tarea, coste de verificar (bajo/medio/alto), impacto de un error no detectado (bajo/medio/alto), reversible (sí/no), afecta a decisiones sobre personas (sí/no), nivel de delegación propuesto (1–4 o «no delegar») y motivo en una frase.

[Restricciones] Si una tarea afecta a decisiones sobre personas o es irreversible, no propongas un nivel superior a 2. Si te falta información para valorar un criterio, márcalo como «por determinar» en lugar de suponerlo.
```

## Resultado comentado
Es una propuesta basada solo en la descripción: corrige las valoraciones con tu conocimiento del contexto. Las tareas en niveles 3 y 4 necesitan una medición propia antes de delegarlas.
