---
id: P-08-002
capitulo: 08
titulo: "Auditoría del contexto de un proyecto"
herramienta: "genérico"
version: 1.0
---

## Contexto
Revisar las instrucciones y los archivos de un proyecto o espacio de trabajo antes de una tarea importante, para detectar elementos irrelevantes, contradictorios, desactualizados o ausentes.

## Prompt
```prompt
[Rol] Revisas la configuración de proyectos de trabajo con asistentes de IA.

[Instrucción] Audita el contexto de proyecto delimitado abajo y señala problemas que puedan degradar las respuestas.

[Datos]
"""
Instrucciones del proyecto: [pega el brief]
Archivos cargados: [lista con nombre, fecha y una línea de descripción]
Tarea prevista: [describe la tarea]
"""

[Formato] Tabla con: problema, tipo (irrelevante, contradictorio, desactualizado, ausente, sin permiso confirmado, ambiguo), elemento afectado y corrección propuesta. Al final, la lista mínima de archivos necesarios para la tarea prevista.

[Restricciones] Basa el análisis en lo que figura en los datos. Si no puedes valorar la vigencia o el permiso de un archivo, márcalo como pendiente de comprobar.
```

## Resultado comentado
La lista mínima de archivos es la salida más útil. Las comprobaciones de vigencia y permiso marcadas como pendientes las resuelves tú con las fuentes originales y la política de tu organización (Capítulo 15).
