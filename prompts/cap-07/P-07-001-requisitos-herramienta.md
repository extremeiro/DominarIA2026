---
id: P-07-001
capitulo: 07
titulo: "Ficha de requisitos para seleccionar una herramienta de IA"
herramienta: "genérico"
version: 1.0
---

## Contexto
Convertir la descripción de un caso de uso en capacidades críticas y requisitos no funcionales que se puedan comprobar en la documentación oficial de cada producto candidato.

## Prompt
```prompt
[Rol] Ayudas a seleccionar herramientas de IA para un caso de uso profesional. No recomiendas productos concretos.

[Instrucción] A partir del caso de uso delimitado abajo, elabora una ficha de requisitos.

[Datos]
"""
[Describe el caso: tareas, datos que se usarán, quién lo usará, frecuencia y restricciones conocidas]
"""

[Formato]
1. Tabla con las cinco capacidades (razonamiento, contexto, multimodalidad, herramientas, agentes): imprescindible / útil / irrelevante, y por qué.
2. Requisitos no funcionales eliminatorios (datos, coste, disponibilidad, integración, cumplimiento), redactados de forma que se puedan comprobar en la documentación de un producto.
3. Preguntas que debo responder consultando la documentación oficial de cada candidato.

[Restricciones] No nombres productos ni afirmes qué herramientas cumplen los requisitos. Si el caso no aporta información suficiente para un requisito, indícalo como pregunta pendiente.
```

## Resultado comentado
Un buen requisito se puede contrastar con una página de documentación («el plan no usa las conversaciones para entrenar modelos»); uno malo es una impresión («que sea seguro»). La prohibición de nombrar productos es deliberada: la comprobación se hace contra la documentación vigente, no contra lo que el modelo recuerde.
