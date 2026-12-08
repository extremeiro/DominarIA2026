"""Medición de tokens del Capítulo 2; imprime JSON por la salida estándar."""
import json
import sys
from importlib.metadata import version

try:
    import tiktoken
except ImportError:
    raise SystemExit(
        "Instala las dependencias: python -m pip install -r "
        "exercises/cap-02/requirements.txt"
    )

ENCODING = "cl100k_base"
TERMINOS = ("anticonstitucionalmente", "ciberseguridad", "1984", "código", "ferrocarril")


def medir():
    installed = version("tiktoken")
    if installed != "0.12.0":
        raise SystemExit(f"Se requiere tiktoken 0.12.0; versión instalada: {installed}")
    encoding = tiktoken.get_encoding(ENCODING)
    rows = []
    for term in TERMINOS:
        ids = encoding.encode(term)
        rows.append({
            "texto": term,
            "ids": ids,
            "numero_tokens": len(ids),
            "bytes_por_token_hex": [
                encoding.decode_single_token_bytes(token).hex() for token in ids
            ],
            "reconstruccion": encoding.decode(ids),
        })
    return {
        "tiktoken": installed,
        "encoding": ENCODING,
        "terminos": rows,
        "letras_r_en_ferrocarril": "ferrocarril".count("r"),
    }


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(medir(), ensure_ascii=False, indent=2))
