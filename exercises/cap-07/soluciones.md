# Capítulo 7 — Soluciones y criterios de aceptación

Estos ejercicios dependen de tu caso de uso y de las herramientas a las que tengas acceso. Los ejemplos muestran el nivel de detalle esperado; no son recomendaciones de producto.

## 1. Mapa de capacidades

Ejemplo para el proyecto ancla del Capítulo 6 (resumen semanal de incidencias de soporte):

| Capacidad | Valoración | Motivo |
|---|---|---|
| Razonamiento | Útil | Agrupar incidencias exige criterio, pero no problemas de varios pasos |
| Contexto | Imprescindible | La exportación semanal tiene cientos de filas |
| Multimodalidad | Irrelevante | Solo texto y tablas |
| Herramientas | Útil | Ejecutar código facilitaría recuentos exactos (PAL, Capítulo 5) |
| Agentes | Irrelevante | El proceso es manual y semanal |

Requisitos eliminatorios bien redactados:

- «El plan contratado no utiliza las conversaciones ni los ficheros para entrenar modelos» (comprobable en la política de datos del plan).
- «Admite ficheros CSV de al menos 5 MB» (comprobable en la página de límites).
- «La empresa ha autorizado la herramienta para datos de clientes» (comprobable en la política interna).

Requisito mal redactado y su corrección: «que sea seguro» → «los datos se almacenan en la Unión Europea según el contrato de tratamiento de datos del proveedor».

**Criterios de aceptación:** las cinco capacidades valoradas con motivo; al menos tres requisitos eliminatorios comprobables en una fuente identificable; los requisitos vagos se han reescrito.

## 2. Evaluación comparativa

**Criterios de aceptación:**

- La batería se ha revisado y ajustado antes de ejecutarla, y se parece al trabajo real.
- Ambas herramientas reciben exactamente las mismas tareas y datos.
- La matriz registra herramienta, plan, modelo o versión mostrada y fecha.
- La decisión se basa en diferencias concretas por tarea, no solo en el total.
- Se identifica qué diferencias podrían deberse al azar. Una diferencia de un punto en una sola tarea y una sola ejecución no basta para decidir; repetir esa tarea dos o tres veces aclara si es estable.

Un resultado frecuente es que ambas herramientas obtienen puntuaciones parecidas. En ese caso, decide por los requisitos no funcionales, como coste, integración o política de datos, y no fuerces una diferencia.

## 3. Plan de dominio

**Criterios de aceptación:** los seis puntos están completos; cada afirmación sobre la política de datos o los límites lleva la URL de la documentación oficial y la fecha de consulta; se distingue entre lo que dice la documentación del plan concreto y lo que dice la de otros planes del mismo producto. Si la documentación no aclara un punto, anótalo como pendiente y no lo deduzcas.

## 4. Ficha de modelo

**Criterios de aceptación:** la ficha procede del fabricante del modelo, con URL y fecha; se anotan tres limitaciones o usos desaconsejados citados literalmente o con referencia a su sección; se razona si alguno afecta a tu caso. Si el producto no indica qué modelo usa, anótalo: es información relevante para el plan de dominio.
