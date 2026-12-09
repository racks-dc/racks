# Variante B: Cloudflare Pages + Access (repo privado, con login)

Objetivo: repo privado, ficha solo accesible a quien tenga cuenta de correo
autorizada. Plan Free de Cloudflare: hasta **50 usuarios**, coste 0 EUR.

## 1. Publicar el sitio

El sitio se construye con Python (no hace falta Ruby). Desde la raiz del repo:

```
python3 tools/build_site.py          # genera _site/
npx wrangler pages deploy _site      # primera vez: login en el navegador
```

Queda en `https://racks.pages.dev`. Alternativa sin wrangler: conectar el repo en
Cloudflare Pages y usar como *build command* `python3 tools/build_site.py` y como
*output directory* `_site` (el repo tiene que ser visible para Cloudflare, por eso
se conecta via GitHub App y no hace falta hacerlo publico).

## 2. Poner el login delante (Cloudflare Access)

Zero Trust > Access > Applications > *Add an application* > Self-hosted:

| Campo | Valor |
|---|---|
| Application name | Fichas de racks |
| Domain | `racks.pages.dev` (y el dominio propio si lo hay) |
| Session duration | 1 week (comodo para tecnicos) |

Politica (Policies > Add a policy):

| Campo | Valor |
|---|---|
| Action | Allow |
| Include | Emails: tu correo + correos de los clientes que corresponda |
| Require | (nada, o pais ES si no viajas) |

Metodo de login: One-time PIN (correo). No hay que dar de alta a nadie: el cliente
mete su email, recibe un codigo de 6 digitos y entra durante una semana.

## 3. Sumar un cliente nuevo

Anadir su correo a la politica `Include > Emails`. Tarda 10 segundos y no se
reimprime el QR: la URL es la misma.

## 4. Que hace cada fichero

- `_headers` (en `cloudflare/`, se copia a `_site/`): noindex, sin marcos,
  sin referrer. Evita que Google indexe las fichas.
- `robots.txt` (raiz): `Disallow: /` como segunda barrera.
- `wrangler.toml` (raiz): nombre del proyecto y carpeta de salida.

## 5. Avisos

- Access bloquea la pagina, pero el **repo** debe seguir privado: el repo es la
  fuente, la pagina es solo la vitrina.
- Con Access, `curl` o un bot reciben un 302 al login: los QR funcionan igual
  porque abren el navegador con sesion.
- Si el cliente no tiene costumbre de mirar el correo, manda tu el PIN a mano o
  usa Google/Microsoft como IdP.
- Limite Free de 50 usuarios *que se autentican*; las visitas anonimas no cuentan.
