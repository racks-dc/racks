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


def check():
    """Falla si un nombre privado (cliente/alias) aparece en las fichas publicadas."""
    datos = racks()
    fichas = sorted((RAIZ / "racks").glob("rack-*.md"))
    problemas = []
    for r in datos:
        privados = [x for x in [r.get("cliente"), *(r.get("alias_privados") or [])] if x]
        for nombre in privados:
            patron = re.compile(re.escape(nombre), re.IGNORECASE)
            propietarios = {r["id"], *[x.lower() for x in privados]}
            for f in fichas:
                # los nombres del propio rack tampoco deben publicarse: el id ya identifica
                for linea_no, linea in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                    if patron.search(linea):
                        problemas.append(f"{f.name}:{linea_no} contiene «{nombre}» (rack {r['id']})")
    if problemas:
        print("FUGA DE DATOS PRIVADOS en fichas publicadas:", file=sys.stderr)
        for p in problemas:
            print("  -", p, file=sys.stderr)
        return 1
    print(f"OK: ninguna ficha publicada contiene nombres de cliente ({len(fichas)} fichas revisadas)")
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