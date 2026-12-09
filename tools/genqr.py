#!/usr/bin/env python3
"""Genera QR para etiquetas Brady a partir de una URL.

Uso:
    python3 tools/genqr.py https://racks.midominio.es/a3
    python3 tools/genqr.py https://racks.midominio.es/a3 --mm 0.5 --out qr/a3

Salidas: <out>.svg (vectorial, el que se manda a Brady Workstation/LabelMark)
         <out>.pdf (mismo tamano, listo para imprimir)
Requisito: pip install segno
"""
import argparse
import pathlib
import sys

import segno

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--mm", type=float, default=0.5,
                    help="tamano de modulo en mm (0.4 minimo, 0.5 recomendado)")
    ap.add_argument("--quiet", type=int, default=4, help="zona de silencio en modulos")
    ap.add_argument("--out", default="", help="ruta base de salida sin extension")
    a = ap.parse_args()

    if a.mm < 0.4:
        print("AVISO: modulo < 0.4 mm no se lee bien en etiquetas termicas.", file=sys.stderr)

    qr = segno.make_qr(a.url, error="m")  # correccion M: equilibrio tamano/robustez
    n = qr.symbol_size(scale=1, border=0)[0]
    lado = (n + 2 * a.quiet) * a.mm
    out = pathlib.Path(a.out or ("qr/" + a.url.rstrip("/").split("/")[-1].replace(".html", "")))
    out.parent.mkdir(parents=True, exist_ok=True)

    # SVG: escala en mm reales. PDF: segno usa puntos (1 pt = 0,3528 mm).
    qr.save(out.with_suffix(".svg"), scale=a.mm, unit="mm",
            border=a.quiet, dark="#000000", light="#ffffff")
    qr.save(out.with_suffix(".pdf"), scale=a.mm / 0.352777778,
            border=a.quiet, dark="#000000", light="#ffffff")

    print(f"URL          : {a.url}  ({len(a.url)} caracteres)")
    print(f"Version QR   : {qr.version}   modulos: {n}x{n}")
    print(f"Modulo       : {a.mm} mm   zona silencio: {a.quiet} modulos")
    print(f"Etiqueta min : {lado:.1f} x {lado:.1f} mm")
    print(f"Generado     : {out}.svg , {out}.pdf")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
