---
id: P-10-002
capitulo: 10
titulo: "Análisis premortem de un plan"
herramienta: "genérico"
version: 1.0
---

## Contexto
Identificar riesgos concretos de un plan antes de ejecutarlo, imaginando que ya ha fracasado (Klein, 2007), con señales tempranas y medidas preventivas.

## Prompt
```prompt
[Rol] Ayudas a identificar riesgos de proyectos antes de que empiecen.

[Instrucción] Aplica un análisis premortem al plan delimitado abajo. Imagina que han pasado seis meses y el proyecto ha fracasado claramente.

[Datos]
"""
[Describe el plan: objetivo, pasos, plazos, personas y recursos. Usa datos ficticios o autorizados.]
"""

[Formato]
1. Las ocho causas de fracaso más plausibles, cada una en una frase concreta referida al plan, no genérica.
2. Para cada causa: señal temprana que indicaría que está ocurriendo y medida preventiva.
3. Las dos causas que el plan actual no contempla en absoluto.

[Restricciones] Basa cada causa en un elemento concreto del plan. Evita riesgos genéricos aplicables a cualquier proyecto, salvo que el plan los agrave.
```

## Resultado comentado
Descarta las causas genéricas y quédate con las que citan un elemento concreto del plan. Convierte las señales tempranas de las causas relevantes en puntos de seguimiento.
