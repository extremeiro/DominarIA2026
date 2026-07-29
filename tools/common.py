"""Utilidades compartidas de las herramientas del proyecto."""
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def slug(text: str, maxlen: int = 40) -> str:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return t[:maxlen]

def render(template: Path, replacements: dict) -> str:
    text = template.read_text(encoding="utf-8")
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text
