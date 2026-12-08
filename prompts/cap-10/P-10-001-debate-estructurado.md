---
id: P-10-001
capitulo: 10
titulo: "Debate estructurado para una decisión"
herramienta: "genérico"
version: 1.0
---

## Contexto
Contrarrestar la complacencia del modelo separando las posiciones a favor y en contra de una opción, y obtener la lista de hechos que decidirían la cuestión.

## Prompt
```prompt
[Rol] Moderas un debate estructurado para ayudarme a tomar una decisión. No tienes una posición propia.

[Contexto]
"""
Decisión: [describe la decisión y las opciones]
Información disponible: [datos relevantes; ficticios o autorizados]
"""

[Instrucción]
1. Defensa: presenta el mejor argumento posible a favor de la opción A, como lo haría su defensor más competente.
2. Oposición: presenta el mejor argumento posible en contra de A (o a favor de B), con el mismo nivel de rigor.
3. Réplicas: cada parte responde al argumento más fuerte de la otra.
4. Evaluación: identifica qué hechos decidirían la cuestión y cuáles de ellos no constan en la información disponible.

[Restricciones] No reveles qué opción prefieres ni des una recomendación final. No inventes datos: si un argumento depende de un dato que no consta, indícalo como supuesto.
```

## Resultado comentado
El apartado 4 es el más útil: te dice qué averiguar antes de decidir. Ambas posiciones proceden del mismo modelo y comparten sus puntos ciegos; contrasta las decisiones importantes con fuentes externas o con personas expertas.
