#!/usr/bin/env python3
"""Indice interno de racks: id publicado -> sitio/cliente real.

El indice NO vive en este repositorio (es publico). Se lee de:
  $RACKS_INDICE  o  ~/serviciotecnico/instalaciones/indice-racks.json

Uso:
  indice.py ver                 # lista id -> sitio
  indice.py buscar <texto>      # por id, sitio, cliente o alias
  indice.py check               # avisa si un nombre privado aparece en racks/*.md
"""
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INDICE = Path(
    os.environ.get(
        "RACKS_INDICE",
        Path.home() / "serviciotecnico" / "instalaciones" / "indice-racks.json",
    )
)


def cargar():
    if not INDICE.exists():
        sys.exit(f"No encuentro el indice interno: {INDICE}")
    return json.loads(INDICE.read_text(encoding="utf-8"))


def racks():
    return cargar()["racks"]


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def ver():
    meta = cargar()
    datos = meta["racks"]
    print(f"{len(datos)} racks · repo: {meta.get('repo', '-')} · web: {meta.get('web', '-')}")
    for r in datos:
        sitio = r.get("sitio") or "-"
        cliente = r.get("cliente") or "-"
        print(f"{r['id']:<8} {cliente:<22} {sitio:<26} {r.get('ciudad') or '-':<12} {r.get('estado') or ''}")
        if r.get("notas"):
            print(f"{'':<8} {r['notas']}")


def buscar(texto):
    q = norm(texto)
    hits = []
    for r in racks():
        campos = [r["id"], r.get("sitio"), r.get("cliente"), r.get("ciudad"), *(r.get("alias_privados") or [])]
        if any(q in norm(c) or norm(c) in q for c in campos if c):
            hits.append(r)
    if not hits:
        sys.exit(f"Sin coincidencias para «{texto}»")
    for r in hits:
        print(f"{r['id']:<8} {r.get('cliente') or '-':<22} {r.get('sitio') or '-':<26} {r.get('url')}")
        if r.get("notas"):
            print(f"{'':<8} {r['notas']}")


IP_PRIVADA = re.compile(
    r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}"
    r"|192\.168\.\d{1,3}\.\d{1,3}"
    r"|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b"
)


def check():
    """Falla si una ficha publicada lleva datos que no deben ser publicos.

    Revisa racks/rack-*.md buscando:
      - nombres de cliente y alias privados del indice interno
      - SSID de las redes WiFi del indice
      - direcciones IP privadas (RFC 1918) en cualquier ficha

    Sin indice interno (p. ej. en GitHub Actions, donde el indice no se publica)
    solo hace las comprobaciones genericas (IPs) y lo avisa. Con
    RACKS_CHECK_ESTRICTO=1 la ausencia del indice es un error.
    """
    datos = None
    if INDICE.exists():
        datos = cargar()["racks"]
    elif os.environ.get("RACKS_CHECK_ESTRICTO") == "1":
        sys.exit(f"No encuentro el indice interno: {INDICE} (RACKS_CHECK_ESTRICTO=1)")

    fichas = sorted((RAIZ / "racks").glob("rack-*.md"))
    problemas = []

    if datos is None:
        print(f"AVISO: sin indice interno ({INDICE}); solo comprobaciones genericas", file=sys.stderr)
    else:
        ssids = sorted({w.get("ssid") for r in datos for w in (r.get("wifi") or []) if w.get("ssid")})
        for r in datos:
            privados = sorted({x for x in [r.get("cliente"), *(r.get("alias_privados") or [])] if x})
            for nombre in privados:
                patron = re.compile(re.escape(nombre), re.IGNORECASE)
                for f in fichas:
                    # los nombres del propio rack tampoco deben publicarse: el id ya identifica
                    for linea_no, linea in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                        if patron.search(linea):
                            problemas.append(f"{f.name}:{linea_no} contiene «{nombre}» (rack {r['id']})")
        for f in fichas:
            for linea_no, linea in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                for ssid in ssids:
                    if ssid.lower() in linea.lower():
                        problemas.append(f"{f.name}:{linea_no} contiene el SSID «{ssid}»")

    for f in fichas:
        for linea_no, linea in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for ip in sorted(set(IP_PRIVADA.findall(linea))):
                problemas.append(f"{f.name}:{linea_no} contiene la IP privada «{ip}»")

    if problemas:
        print("FUGA DE DATOS PRIVADOS en fichas publicadas:", file=sys.stderr)
        for p in problemas:
            print("  -", p, file=sys.stderr)
        return 1
    print(
        f"OK: {len(fichas)} fichas sin nombres de cliente, SSIDs ni IPs privadas"
        + (" (sin indice: solo IPs)" if datos is None else "")
    )
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in {"ver", "buscar", "check"}:
        sys.exit(__doc__)
    cmd, *resto = sys.argv[1:]
    if cmd == "ver":
        ver()
    elif cmd == "check":
        sys.exit(check())
    else:
        if not resto:
            sys.exit("Falta el texto a buscar")
        buscar(" ".join(resto))