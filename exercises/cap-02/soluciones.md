# Capítulo 2 — Medición, soluciones y criterios de aceptación

## 1. Medir tokens

Referencia: Python 3.11 o posterior, tiktoken 0.12.0 y vocabulario `cl100k_base`. El ejercicio mide texto aislado; no incluye el formato de una conversación, imágenes, herramientas ni otros conceptos de facturación.

Desde la carpeta raíz, crea un entorno local e instala las dependencias:

```console
python -m venv .venv-ejercicios
```

En Windows:

```console
.venv-ejercicios\Scripts\python -m pip install -r exercises/cap-02/requirements.txt
.venv-ejercicios\Scripts\python exercises/cap-02/inspeccionar_tokens.py
```

En macOS o Linux:

```console
.venv-ejercicios/bin/python -m pip install -r exercises/cap-02/requirements.txt
.venv-ejercicios/bin/python exercises/cap-02/inspeccionar_tokens.py
```

Necesitas conexión para instalar paquetes y, en la primera ejecución, descargar el vocabulario. El script solo procesa los términos ficticios incluidos y no llama a una API de generación ni requiere una cuenta de pago. Usa los ejecutables del entorno para no cambiar los paquetes de otros proyectos.

**Alternativa sin instalación:** abre [resultado-referencia.json](resultado-referencia.json). Contiene una ejecución del script, no una segmentación propuesta por un asistente. Copia su contenido en el campo de datos de `P-02-001` y compara la explicación con la medición.

Cada fila registra texto, identificadores, número de tokens, bytes por token en hexadecimal y reconstrucción. Los bytes evitan presentar como caracteres completos fragmentos que pueden cortar una secuencia UTF-8. Al concatenarlos y decodificarlos debes recuperar exactamente el texto original.

**Criterios de aceptación:** identificar versión y vocabulario; conservar todos los recuentos de referencia; reconstruir cada texto; distinguir tokens, bytes y caracteres; obtener cuatro letras «r» en «ferrocarril». Si el asistente inventa identificadores o atribuye un fallo inevitable al modelo, corrige esa explicación con los datos. No extrapoles estos recuentos a otros tokenizadores.

## 2. Diseñar una herramienta

Ejemplo de esquema de argumentos, independiente del formato de envoltura de cada proveedor:

```json
{
  "type": "object",
  "properties": {
    "orden_id": {
      "type": "string",
      "minLength": 1,
      "description": "Identificador de la orden de compra que se desea consultar"
    }
  },
  "required": ["orden_id"],
  "additionalProperties": false
}
```

Nombre: `consultar_orden`. Descripción: «Consulta el estado de una orden de compra accesible para el usuario autenticado; no modifica la orden».

**Criterios de aceptación:** nombre y propósito inequívocos; `orden_id` obligatorio de tipo cadena; campos extra rechazados; ausencia de operaciones de escritura. La aplicación valida argumentos, autentica al usuario y comprueba su autorización sobre la orden antes de consultar el ERP. La identidad procede de la sesión autenticada, no de un identificador que invente el modelo. Para una orden no autorizada devuelve un error controlado sin revelar sus datos.

## 3. Interpretar la inferencia

Los bloques Transformer transforman las representaciones de los tokens. La proyección de salida produce logits sobre el vocabulario; la estrategia de selección utiliza esas puntuaciones para elegir el siguiente token. El identificador generado se incorpora a la secuencia y el ciclo continúa hasta una condición de parada.

En atención causal, una máscara impide atender a posiciones futuras. El diagrama simplifica los detalles de ejecución, incluida la reutilización de cálculos mediante caché. La persistencia de historial o preferencias está fuera de ese circuito y corresponde a la aplicación o al servicio.

**Criterios de aceptación:** distinguir vectores, logits e identificadores; explicar selección y retorno autorregresivo; mencionar máscara causal y parada; situar la memoria persistente fuera del modelo de inferencia representado.
