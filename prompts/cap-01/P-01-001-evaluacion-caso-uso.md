---
id: P-01-001
capitulo: 01
titulo: "Evaluación de idoneidad para casos de uso de IA Generativa"
herramienta: "genérico"
version: 1.0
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
4. Veredicto arquitectónico (Descartar / Automatización clásica / IA Generativa / Híbrido RAG + herramientas).

Caso a evaluar:
"""
[Inserte aquí la descripción del caso de negocio]
"""

[Formato] Responde en una tabla con los cuatro criterios, seguida de un párrafo de recomendación operativa y pasos iniciales.
```

## Resultado comentado
El prompt obliga al modelo a adoptar una postura analítica y no complaciente, categorizando objetivamente si la solución requiere IA generativa o si una simple consulta SQL o regla condicional es más eficiente, económica y segura.

