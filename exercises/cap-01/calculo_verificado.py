"""Compra ficticia del Capítulo 1; Python 3.11+, sin dependencias externas."""
from decimal import Decimal, ROUND_HALF_UP


def calcular_compra():
    subtotal = Decimal(37) * Decimal("19.95")
    descuento = subtotal * Decimal("0.12")
    base = subtotal - descuento
    impuesto = base * Decimal("0.21")
    total = (base + impuesto).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return {
        "subtotal": subtotal,
        "descuento": descuento,
        "base": base,
        "impuesto": impuesto,
        "total": total,
    }


if __name__ == "__main__":
    for concepto, importe in calcular_compra().items():
        print(f"{concepto}: {importe} EUR")
