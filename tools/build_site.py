#!/usr/bin/env python3
"""Genera el sitio estatico en _site/ a partir de los .md (sin Ruby ni Jekyll).

Uso:
    python3 tools/build_site.py            # construye _site/
    python3 tools/build_site.py --serve    # construye y sirve en :8000

Soporta el subconjunto de Liquid que usa _layouts/rack.html:
  {% if page.a or page.b %}...{% endif %}, {{ page.x }}, {{ content }},
  {{ 'algo' | relative_url }}, {{ page.a | default: page.b }}
"""
from __future__ import annotations

import argparse
import functools
import http.server
import pathlib
import re
import shutil
import socketserver
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)
# Solo bloques SIN if anidados: asi los anidados se resuelven de dentro afuera.
IF_RE = re.compile(r"\{%-?\s*if\s+([^{}%]+?)\s*-?%\}((?:(?!\{%-?\s*if\b).)*?)\{%-?\s*endif\s*-?%\}", re.S)
VAR_RE = re.compile(r"\{\{-?\s*(.*?)\s*-?\}\}", re.S)
LINK_MD = re.compile(r"\]\(([^)\s]+?)\.md(#[^)]*)?\)")


def parse_front_matter(text: str) -> tuple[dict, str]:
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm, m.group(2)


def truthy(expr: str, page: dict) -> bool:
    for part in re.split(r"\s+or\s+", expr):
        part = part.strip()
        if " and " in part:
            if all(truthy(p, page) for p in part.split(" and ")):
                return True
            continue
        key = part[5:] if part.startswith("page.") else part
        val = page.get(key)
        if val not in (None, "", "false", "False", "0"):
            return True
    return False


def subst_var(expr: str, page: dict, content: str, base: str) -> str:
    expr = expr.strip()
    if expr == "content":
        return content
    parts = [p.strip() for p in expr.split("|")]
    head, filters = parts[0], parts[1:]
    if head.startswith("page."):
        val = page.get(head[5:], "")
    elif head.startswith(("'", '"')) and head.endswith((("'" if head[0] == "'" else '"'))):
        val = head[1:-1]
    else:
        val = head
    for f in filters:
        name = f.split(":", 1)[0].strip()
        if name == "relative_url":
            val = base + str(val).lstrip("/")
        elif name == "default":
            fallback = f.split(":", 1)[1].strip()
            if not val:
                val = page.get(fallback[5:], "") if fallback.startswith("page.") else fallback
        elif name == "date":
            pass
        else:
            print(f"  aviso: filtro Liquid no soportado '{name}'", file=sys.stderr)
    return str(val)


def render(tpl: str, page: dict, content: str, base: str = "/") -> str:
    prev = None
    while prev != tpl:                     # bloques if anidados / sucesivos
        prev = tpl
        tpl = IF_RE.sub(lambda m: m.group(2) if truthy(m.group(1), page) else "", tpl)
    return VAR_RE.sub(lambda m: subst_var(m.group(1), page, content, base), tpl)


def build() -> int:
    layout_file = ROOT / "_layouts" / "rack.html"
    layout = layout_file.read_text(encoding="utf-8")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    pages = sorted((ROOT / "racks").glob("*.md"))
    pages = [p for p in pages if not p.name.startswith("_")]
    indice: list[dict] = []
    n = 0
    for src in pages:
        fm, body = parse_front_matter(src.read_text(encoding="utf-8"))
        if src.name.startswith("_") or not fm:
            continue
        html_body = markdown.markdown(body, extensions=["tables", "fenced_code", "attr_list"])
        html_body = LINK_MD.sub(lambda m: f"]({m.group(1)}.html{m.group(2) or ''})", html_body)
        # envuelve cada tabla para que pueda desplazarse en movil
        html_body = html_body.replace("<table>", '<div class="table-wrap"><table>')
        html_body = html_body.replace("</table>", "</table></div>")
        slug = src.stem[5:] if src.stem.startswith("rack-") else src.stem
        page = {"layout": "rack", "slug": slug, **fm}
        dest = OUT / src.relative_to(ROOT).with_suffix(".html")
        # rutas relativas: funciona igual en /  que en /racks/ (project site)
        depth = len(dest.relative_to(OUT).parts) - 1
        page["base"] = "../" * depth
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(layout, page, html_body, base=page["base"]), encoding="utf-8")
        # URL corta: /a3/ ademas de /racks/rack-a3.html (la que usa el QR)
        if src.parent.name == "racks":
            alias = OUT / str(page["slug"]) / "index.html"
            alias.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, alias)
        indice.append({"slug": slug, "title": fm.get("title", slug),
                       "ubicacion": fm.get("ubicacion", ""),
                       "actualizado": fm.get("actualizado", "")})
        print(f"  {src.relative_to(ROOT)} -> {dest.relative_to(ROOT)}")
        n += 1

    # indice generado solo, a partir de los front matter (no hay que mantenerlo a mano)
    filas = ["| Rack | Ubicacion | Actualizado |", "|---|---|---|"]
    for it in sorted(indice, key=lambda x: x["slug"]):
        filas.append(f'| [{it["title"]}]({it["slug"]}/) | {it["ubicacion"] or "&mdash;"} '
                     f'| {it["actualizado"] or "&mdash;"} |')
    cuerpo = "\n".join(filas) + (
        "\n\nPara anadir un rack: crear `racks/rack-XX.md` con cabecera "
        "(`layout`, `title`, `ubicacion`, `actualizado`) y publicar. "
        "El indice se genera solo.\n")
    html = markdown.markdown(cuerpo, extensions=["tables"])
    html = html.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    portada = {"layout": "rack", "slug": "index", "title": "Fichas de racks", "base": ""}
    (OUT / "index.html").write_text(render(layout, portada, html), encoding="utf-8")
    print("  indice generado -> _site/index.html")

    for extra in ("robots.txt", "_headers", "CNAME", "assets"):
        s = ROOT / "cloudflare" / extra
        if not s.exists():
            s = ROOT / extra
        if s.exists():
            if s.is_dir():
                shutil.copytree(s, OUT / extra)
            else:
                shutil.copy2(s, OUT / extra)
    print(f"OK: {n} paginas en {OUT.relative_to(ROOT)}/")
    return n


def serve(port: int) -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"sirviendo http://localhost:{port}/  (Ctrl+C para parar)")
        httpd.serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--serve", action="store_true")
    ap.add_argument("--port", type=int, default=8000)
    a = ap.parse_args()
    if build() == 0:
        sys.exit("error: ninguna pagina generada")
    if a.serve:
        serve(a.port)
