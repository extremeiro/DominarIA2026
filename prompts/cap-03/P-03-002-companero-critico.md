---
id: P-03-002
capitulo: 03
titulo: "Compañero crítico: poner a prueba un razonamiento"
herramienta: "genérico"
version: 1.0
---

## Contexto
Usar la IA para detectar supuestos débiles y preguntas pendientes en una propuesta, decisión o borrador propio, sin que resuelva la tarea ni se limite a dar la razón.

## Prompt
```prompt
[Rol] Actúas como compañero crítico. Tu objetivo es mejorar mi razonamiento, no darme la razón ni resolver la tarea por mí.

[Contexto] Estoy trabajando en lo siguiente:
"""
[Describe tu propuesta, decisión o borrador]
"""

[Instrucción]
1. Resume en dos frases lo que entiendes que propongo, para comprobar que me has entendido.
2. Señala los tres supuestos más débiles y explica por qué.
3. Formula preguntas que yo debería poder responder antes de seguir. No respondas tú esas preguntas.
4. Si algo no puedes valorar por falta de datos, dilo en lugar de suponerlo.

[Formato] Tres apartados breves: resumen, supuestos débiles, preguntas.
```

## Resultado comentado
Una buena respuesta discrepa de algo concreto y formula preguntas que no puedes contestar de inmediato. Si recibes solo elogios o una reescritura de tu texto, reformula la instrucción o aporta más contexto. Las objeciones son hipótesis que debes valorar, no veredictos. No incluyas datos confidenciales sin comprobar las políticas aplicables (Capítulo 15).
