---
id: P-01-001
capitulo: 01
titulo: "Evaluación de idoneidad para casos de uso de IA Generativa"
herramienta: "genérico"
version: 1.1
---

## Contexto
Evaluar si un problema o proceso operativo empresarial es adecuado para abordarse mediante modelos fundacionales (IA generativa) o si debe resolverse con automatización determinista clásica (scripts, RPA o bases de datos relacionales).

## Prompt
```prompt
[Rol] Eres un arquitecto de soluciones de Inteligencia Artificial especializado en evaluar la viabilidad técnica y operativa de proyectos.

[Contexto] Una organización está evaluando implementar soluciones de IA para optimizar procesos internos y requiere distinguir qué problemas aportan valor real con modelos de lenguaje y cuáles introducen riesgos o complejidad innecesaria.

[Instrucción] Evalúa la siguiente propuesta de caso de uso analizando:
1. Necesidad de procesamiento cognitivo vs. determinista.
2. Tolerancia al error y probabilidad de alucinación.
3. Disponibilidad y privacidad de datos.
4. Veredicto arquitectónico (Descartar / Automatización clásica / IA Generativa / Híbrido con fuentes y/o herramientas).
Distingue hechos, supuestos y datos que faltan. No inventes tasas de error ni ahorros: propón cómo medirlos.

Caso a evaluar:
"""
[Inserte aquí la descripción del caso de negocio]
"""

[Formato] Responde en una tabla con los cuatro criterios, seguida de un párrafo de recomendación operativa y pasos iniciales.
```

## Resultado comentado
El prompt organiza una evaluación inicial; no garantiza objetividad ni permite estimar una probabilidad de alucinación sin mediciones. Aporta datos ficticios o autorizados, separa hechos de supuestos y contrasta la recomendación con requisitos y pruebas. Para el caso hipotético de soporte del capítulo, se espera revisión humana y medición de errores y tiempos antes de adoptar el flujo. Consulta la rúbrica en `exercises/cap-01/soluciones.md`.
