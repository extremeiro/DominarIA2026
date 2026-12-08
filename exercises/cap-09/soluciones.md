# Capítulo 9 — Soluciones y criterios de aceptación

Usa casos anonimizados o ficticios. No incluyas datos personales ni información confidencial en los estándares o ejemplos.

## 1. Entrevista de extracción

**Criterios de aceptación:** la entrevista parte de al menos un caso aceptado y uno rechazado; el borrador contiene entre cinco y diez reglas, cada una con prioridad y motivo; se ha contrastado con dos casos nuevos y se documenta qué reglas fallaron y cómo se corrigieron. Es normal que el primer borrador tenga reglas demasiado generales o que se solapen. Que el contraste con casos nuevos obligue a cambiar algo demuestra que el ejercicio funciona.

## 2. De impresión a regla

Ejemplo para «el informe tiene que ser claro» (informe mensual para el comité de dirección):

| ID | Regla | Prioridad | Motivo | Cumple | No cumple |
|---|---|---|---|---|---|
| C1 | La primera frase indica la decisión que se pide o la conclusión principal | Obligatoria | El comité lee el principio | «Proponemos ampliar el turno de tarde en marzo.» | «Este informe repasa la evolución del trimestre.» |
| C2 | Cada sección empieza con una frase que resume su contenido | Preferencia | Permite leer en diagonal | «Las incidencias bajaron un 8 %.» | «En cuanto a las incidencias, cabe señalar…» |
| C3 | No aparecen siglas sin definir en su primera mención | Obligatoria | Parte del comité no es técnica | «Acuerdo de nivel de servicio (SLA)» | «El SLA se incumplió.» |

Parte del criterio que no se convierte bien en regla: «que se entienda a la primera». Se aproxima mejor con un ejemplo modelo anotado y una prueba de lectura con alguien del público destinatario.

**Criterios de aceptación:** tres criterios vagos convertidos en reglas; cada regla supera la prueba de dos personas, es decir, dos revisores no discreparían sobre si se cumple; ejemplos que cumplen y que no cumplen; se identifica al menos un aspecto que no se deja convertir en regla.

## 3. Revisión con estándar

**Criterios de aceptación:** cada observación cita un fragmento literal y un ID de regla; se han comprobado tres observaciones y se anota si eran correctas; las situaciones no cubiertas se registran en la plantilla y al menos una se convierte en regla nueva o en caso límite; el estándar sube de versión con una entrada en su registro de cambios.

## 4. Auditoría de memoria

Ejemplo de clasificación:

| Elemento guardado | Clasificación | Acción |
|---|---|---|
| «Prefiere respuestas en español con tuteo» | Memoria | Conservar |
| «Trabaja en el proyecto de migración del cliente X» | *Brief* del proyecto | Mover al *brief* y borrar de memoria |
| «El precio del servicio Y es 40 €» (de hace un año) | No guardar (caduca) | Borrar |
| Nombre y cargo de una compañera con una valoración | No guardar | Borrar |

**Criterios de aceptación:** todos los elementos de la memoria están clasificados; los cambios se han aplicado en la herramienta; lo valioso se ha copiado a un documento propio; se ha comprobado en la documentación de la herramienta cómo se borra un elemento y si el borrado es inmediato.
