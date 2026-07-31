# Changelog

Formato basado en Keep a Changelog. Versionado descrito en `PROJECT_CHARTER.md` §10.

## [No publicado]
### Añadido
- Pruebas unitarias para utilidades, generadores, build y validación de versiones.
- Dependencias reproducibles del portal en `requirements-docs.txt`.
- Estructura companion inicial para los recursos del Capítulo 1.
- v2.0 del repositorio: herramientas propias (`tools/`), CI en tres flujos (validate/build/publish), ficheros de comunidad y release automatizada por tag.
- v1.0: estructura inicial, índice v1.0, guía editorial v1.0, charter, plantillas, stubs y pipeline.

### Cambiado
- La validación informa del estado editorial real y bloquea la publicación estricta cuando quedan esqueletos.
- La generación exige un motor PDF y deja de aceptar ediciones incompletas como correctas.
- La publicación exige rama `main`, árbol Git limpio, versión válida, etiqueta nueva y resumen explícito.
- Los generadores validan rangos y asignan parte y acto canónicos.
- El Capítulo 0 diferencia los recursos disponibles de los objetivos del companion para la edición 1.0.
