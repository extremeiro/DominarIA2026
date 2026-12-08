#!/usr/bin/env python3
"""extraer_fuente_deb.py — Extrae ficheros de fuentes (.ttf/.otf) de un paquete .deb.

Uso: python tools/extraer_fuente_deb.py PAQUETE.deb CARPETA_DESTINO

Lo utiliza scripts/build-local.ps1 para obtener la fuente Symbola del paquete
oficial de Debian sin depender de `ar` ni `dpkg`. Solo lee el formato ar y el
tar de datos; no ejecuta ningún contenido del paquete.
"""
import io
import sys
import tarfile
from pathlib import Path


def extraer(deb: Path, destino: Path) -> list[Path]:
    data = deb.read_bytes()
    if data[:8] != b"!<arch>\n":
        raise SystemExit(f"ERROR: {deb} no es un paquete .deb (formato ar).")
    destino.mkdir(parents=True, exist_ok=True)
    extraidos = []
    pos = 8
    while pos + 60 <= len(data):
        cabecera = data[pos:pos + 60]
        nombre = cabecera[:16].decode("ascii").strip().rstrip("/")
        tam = int(cabecera[48:58].decode("ascii").strip())
        cuerpo = data[pos + 60:pos + 60 + tam]
        pos += 60 + tam + (tam % 2)
        if not nombre.startswith("data.tar"):
            continue
        with tarfile.open(fileobj=io.BytesIO(cuerpo)) as tar:
            for m in tar.getmembers():
                if m.isfile() and m.name.lower().endswith((".ttf", ".otf")):
                    salida = destino / Path(m.name).name
                    salida.write_bytes(tar.extractfile(m).read())
                    extraidos.append(salida)
    if not extraidos:
        raise SystemExit(f"ERROR: {deb} no contiene fuentes .ttf ni .otf.")
    return extraidos


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for f in extraer(Path(sys.argv[1]), Path(sys.argv[2])):
        print(f"OK fuente {f.name}")


if __name__ == "__main__":
    main()
