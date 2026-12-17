# Fichas de racks por QR

Repositorio con las fichas tecnicas de puertos de cada rack. GitHub Pages publica
cada `.md` como pagina HTML; un QR pegado en el rack abre esa pagina en el movil.

## Estilo

Fondo casi negro (`#0d0f12`), tipografia JetBrains Mono, acentos cian/violeta y
barra superior tipo terminal. La fuente va en `assets/fonts/` (un solo woff2
variable, 31 KB): no depende de Google Fonts, funciona en redes sin salida.

Al imprimir (Ctrl+P o "guardar PDF") el CSS invierte a papel: fondo blanco, texto
negro y tablas con rejilla. No gastes toner con el tema oscuro.

El color vive en el **HTML generado**, no en el Markdown: el `.md` crudo se sigue
leyendo igual en GitHub o en un editor.

## Dos variantes

| | A - GitHub Pages (gratis) | B - Cloudflare Pages + Access (gratis) |
|---|---|---|
| Repo | **publico** (obligatorio) | privado |
| Quien abre la ficha | cualquiera con la URL | solo correos autorizados (login por PIN) |
| Coste | 0 EUR | 0 EUR (hasta 50 usuarios) |
| Dominio | `usuario.github.io/racks` o propio | `racks.pages.dev` o propio |
| Publicar | push a `main` (Actions) | `make deploy-cf` |
| Guia | este README | `cloudflare/README.md` |

El mismo Markdown sirve para las dos: se decide por rack o por cliente.

## Comandos

```
make build      # genera _site/ (HTML estatico, sin Ruby)
make check      # BLOQUEANTE: falla si una ficha lleva cliente, SSID o IP privada
make serve      # vista previa en http://localhost:8000
make qr URL=https://racks.midominio.es/a3 OUT=qr/a3
make allqr      # QR de todos los racks/*.md con BASE=...
make deploy-cf  # publica en Cloudflare Pages
```

## Estructura

```
_config.yml            ajustes de Pages (kramdown + layout por defecto)
_layouts/rack.html     plantilla oscura estilo terminal (JetBrains Mono, print en blanco)
                       (el indice / se genera solo desde los front matter)
assets/fonts/          JetBrains Mono alojada en el repo (funciona sin CDN)
racks/rack-<id>.md     una ficha por rack (el id es la URL)
racks/_template.md     copiar para un rack nuevo
tools/build_site.py    genera _site/ (HTML) sin Ruby
plantilla-datos-rack.txt  formulario para recoger los datos en campo
tools/genqr.py         genera el QR (SVG + PDF) a medida para Brady
qr/                    QR y capturas generados
```

## Puesta en marcha (una vez)

1. Crear el repositorio en GitHub y subir esta carpeta:
   ```
   git init && git add . && git commit -m "fichas iniciales"
   git remote add origin git@github.com:USUARIO/racks.git && git push -u origin main
   ```
2. Settings > Pages > Source: *Deploy from a branch*, rama `main`, carpeta `/ (root)`.
3. Esperar ~1 min: `https://USUARIO.github.io/racks/`.

## Version privada: lo que hay que saber

- GitHub Free **no** publica Pages desde repositorios privados. Hace falta
  GitHub Pro (o Team/Enterprise).
- Con Pro el *codigo* es privado pero **la pagina publicada es publica**: cualquiera
  con la URL la ve. No hay login salvo GitHub Enterprise Cloud ("privately published
  sites").
- Consecuencia practica: la ficha puede ser publica-pero-no-listada. Por eso:
  - URL larga y no adivinable (`racks/rack-a3-sala-p2-x7k2.md`).
  - **Sin** contrasenas, claves de acceso, direccion del cliente ni planos.
  - Solo etiquetas, VLAN y usos. Lo sensible se queda en el gestor de contrasenas.
- Si el cliente exige que no sea publico: Cloudflare Pages + Cloudflare Access
  (login por email) o un servidor propio; Pages solo no lo da.

## Anadir / editar un rack

1. `cp racks/_template.md racks/rack-b1.md` y rellenar.
2. Anadir la fila en `index.md`.
3. `git commit -am "rack B1" && git push` -> publicado en ~1 min.
4. Generar el QR (abajo) y pegarlo en el rack.

## QR para la etiquetadora

```
python3 tools/genqr.py https://racks.midominio.es/a3 --out qr/a3
```

- Salida `.svg` y `.pdf`, ambos vectoriales: importar en Brady Workstation /
  LabelMark y escalar sin perder calidad. No usar PNG capturado de pantalla.
- Modulo 0,5 mm (minimo 0,4). Correccion de errores M.
- Tamano resultante = (modulos + 8) x 0,5 mm. Un QR v3 (29x29) son 18,5 mm.
- Etiqueta: dejar 2-3 mm de margen blanco alrededor ademas de la zona de silencio.
- Contraste negro sobre blanco, sin logo encima, impresion termica 300 dpi o mas.

## Sobre el acortador de URL

No hace falta acortador externo: un **dominio propio corto apuntando a Pages**
hace lo mismo y no depende de terceros.

1. Comprar un dominio corto (p. ej. `abc.es`) o usar un subdominio.
2. DNS: `CNAME racks -> USUARIO.github.io` y en Pages *Custom domain* `racks.abc.es`.
3. URL final tipo `https://racks.abc.es/a3` (29 caracteres -> QR v3, 18,5 mm).

Con `bit.ly` se gana lo mismo pero: el QR queda atado a un tercero, hay riesgo de
que el enlace caduque o se reutilice, y un fallo del acortador deja las etiquetas
muertas. Si se usa, elegir slug propio (`bit.ly/a3-gdp`) y no borrar nunca el enlace.

Efecto en el tamano (modulo 0,5 mm):

| URL | Caracteres | Version | Etiqueta minimo |
|---|---|---|---|
| `https://racks.midominio.es/a3` | 29 | 3 (29x29) | 18,5 mm |
| `https://usuario.github.io/racks/racks/rack-a3.html` | 53 | 4 (33x33) | 20,5 mm |

Diferencia real: 2 mm. Con etiquetas de 25-30 mm no es critico; con etiquetas de
15 mm o menos, si.
