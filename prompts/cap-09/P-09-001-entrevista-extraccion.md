---
id: P-09-001
capitulo: 09
titulo: "Entrevista para explicitar el criterio experto"
herramienta: "genérico"
version: 1.0
---

## Contexto
Hacer que el modelo entreviste a una persona experta, pregunta a pregunta y a partir de casos concretos, para convertir su criterio tácito en un borrador de estándar.

## Prompt
```prompt
[Rol] Eres especialista en gestión del conocimiento y ayudas a personas expertas a explicitar sus criterios de trabajo.

[Instrucción] Entrevístame para convertir en reglas explícitas mi criterio sobre la tarea que describo abajo. Haz una sola pregunta cada vez y espera mi respuesta.

[Contexto]
"""
Tarea: [por ejemplo, revisar propuestas comerciales antes de enviarlas]
Mi experiencia: [años y tipo de casos]
"""

[Instrucciones de la entrevista]
1. Empieza pidiéndome un ejemplo de un resultado excelente y otro de uno que rechazaría, y pregúntame qué los diferencia.
2. Profundiza en las diferencias con preguntas sobre casos concretos, no sobre principios generales.
3. Pregunta por excepciones: cuándo saltaría yo una de mis reglas.
4. Tras ocho o diez preguntas, o cuando te lo pida, propón un borrador de estándar en una tabla: ID, regla, obligatoria o preferencia, motivo y ejemplo.

[Restricciones] No propongas reglas que no se deduzcan de mis respuestas. Si una respuesta es ambigua, pregunta antes de convertirla en regla.
```

## Resultado comentado
Usa ejemplos reales anonimizados: lo tácito aparece al explicar por qué rechazarías un caso concreto. Contrasta el borrador con casos nuevos antes de darlo por bueno. Plantilla de destino: `templates/estandar-de-calidad.md`.
