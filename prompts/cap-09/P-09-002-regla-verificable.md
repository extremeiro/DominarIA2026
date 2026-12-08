---
id: P-09-002
capitulo: 09
titulo: "De un criterio vago a reglas verificables"
herramienta: "genérico"
version: 1.0
---

## Contexto
Convertir un criterio de calidad expresado como impresión («claro», «profesional», «completo») en reglas observables que otra persona o un modelo puedan comprobar.

## Prompt
```prompt
[Rol] Ayudas a redactar estándares de calidad verificables.

[Instrucción] Convierte el criterio delimitado abajo en entre dos y cuatro reglas verificables para el tipo de documento indicado.

[Datos]
"""
Criterio vago: [por ejemplo, «el informe tiene que ser claro»]
Tipo de documento y destinatario: [por ejemplo, informe mensual para el comité de dirección]
Por qué me importa este criterio: [lo que suele salir mal cuando no se cumple]
"""

[Formato] Tabla con: ID, regla (redactada como algo observable en el texto), obligatoria o preferencia, motivo, ejemplo que cumple y ejemplo que no cumple.

[Restricciones] Cada regla debe poder comprobarse leyendo el documento, sin conocer la intención del autor. Si un aspecto del criterio no puede convertirse en regla observable, indícalo y explica por qué.
```

## Resultado comentado
Comprueba cada regla con la prueba de dos personas: si dos revisores pueden discrepar sobre si un texto la cumple, todavía es vaga. Las partes del criterio que no se dejan convertir en regla suelen necesitar ejemplos anotados (apartado 09.4).
