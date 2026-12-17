# Puesta en marcha (checklist)

Marca las casillas según avanzas. Tiempo total: ~15 min la primera vez,
~2 min por rack nuevo a partir de ahí.

---

## 0. Antes de empezar

- [x] Cuenta de GitHub (gratis) — usuario: `racks-dc`
- [ ] Este repo ya está commiteado en local: `/home/debian/racks-qr`
- [ ] Clave SSH creada en este equipo: `~/.ssh/github_racks.pub`

Tu clave pública (esto es lo que se pega en GitHub, no la privada):

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIH9ZHLFJDB5TAuwt0tVib+JCDPMspYMHvYK5Clo/CC+k servicio-tecnico-racks
```

---

## 1. Dar acceso a GitHub (una vez)

1. GitHub > foto de perfil > **Settings** > **SSH and GPG keys** > *New SSH key*.
2. Title: `servicio-tecnico-racks`. Key type: *Authentication key*.
3. Pegar la clave de arriba y guardar.
4. Comprobar desde aqui:

```
ssh -T git@github.com
```

Debe responder `Hi USUARIO! You've successfully authenticated...` (el
"does not provide shell access" es normal).

---

## 2. Crear el repositorio

- [ ] GitHub > **New repository**
- [ ] Nombre: `racks`
- [ ] Visibilidad: **Public** (variante A) / **Private** (variante B)
- [ ] **Sin** README, sin .gitignore, sin licencia (ya los tenemos)
- [ ] Copiar la URL SSH: `git@github.com:USUARIO/racks.git`

---

## 3. Subir el contenido

```
cd /home/debian/racks-qr
git remote add origin git@github.com:USUARIO/racks.git
git push -u origin main
```

---

## 4A. Variante A — GitHub Pages (gratis, pagina publica)

- [ ] Repo > **Settings** > **Pages**
- [ ] Source: **GitHub Actions**
- [ ] Pestaña **Actions**: el workflow "Publicar fichas" debe estar en verde (~40 s)
- [ ] Abrir `https://USUARIO.github.io/racks/`

Listo. Cada `git push` republica solo.

> La pagina es publica: sin contrasenas, sin nombre de cliente, sin planos.

## 4B. Variante B — Cloudflare Pages + Access (gratis, con login)

- [ ] Cloudflare > **Workers & Pages** > *Create* > **Pages** > *Connect to Git*
- [ ] Autorizar GitHub y elegir el repo `racks` (puede ser privado)
- [ ] Build command: `python3 tools/build_site.py`  ·  Output: `_site`
- [ ] Deploy y comprobar `https://racks.pages.dev`
- [ ] **Zero Trust** > Access > Applications > *Add* > Self-hosted
      - Domain: `racks.pages.dev`
      - Policy: *Allow* > Include > **Emails**: tu correo + los del cliente
      - Login method: **One-time PIN**
- [ ] Probar en ventana privada: debe pedir el correo

Detalle completo en `cloudflare/README.md`.

---

## 5. URL corta (opcional, recomendado si imprimes etiquetas pequenas)

Sin dominio propio, la URL es larga (`https://USUARIO.github.io/racks/a3`)
pero el QR sigue cabiendo en 20,5 mm. Con dominio propio baja a 18,5 mm.

- [ ] DNS: `CNAME racks -> USUARIO.github.io` (o el `.pages.dev`)
- [ ] Pages/Cloudflare > Custom domain: `racks.tudominio.es`
- [ ] Ajustar en `Makefile`: `BASE ?= https://racks.tudominio.es`

---

## 6. Primera ficha real

La primera vez, crear el entorno de Python (`make venv`, una sola vez).

```
cd /home/debian/racks-qr
make venv
cp racks/_template.md racks/rack-b1.md     # cambiar XX por el nombre real
nano racks/rack-b1.md                      # equipos, U, puertos, VLAN
                                           # el indice se genera solo, no hay que tocarlo
make build && make serve                   # comprobar en http://localhost:8000
make check                                 # bloqueante: sin fugas, no publica
git add -u && git add racks/rack-b1.md     # NUNCA git add -A (colaria QR y sueltos)
git commit -m "rack B1" && git push
```

Mas corto: `tools/publicar.sh` hace check + build + commit (solo fichas) + push.
No usar `git add -A`: hay QRs y capturas sin versionar que no deben publicarse.

---

## 7. QR para la etiquetadora Brady

```
make qr URL=https://USUARIO.github.io/racks/b1 OUT=qr/b1
```

Salen `qr/b1.svg` y `qr/b1.pdf`:

- Importar el **PDF** en Brady Workstation / LabelMark (vectorial, escala sin pixelar).
- Tamano de etiqueta: 22 x 22 mm minimo (QR 18,5 mm + margen).
- Modulo 0,5 mm, correccion M, negro sobre blanco, sin logo encima.
- Imprimir y **probar con el movil antes de pegar** en el rack.

Para todos los racks de golpe:

```
make allqr BASE=https://USUARIO.github.io/racks
```

---

## 8. Rutina de mantenimiento

| Cuando | Que hacer |
|---|---|
| Cambia un puerto | editar el `.md` > commit > push (1 min) |
| Rack nuevo | copiar `_template.md`, anadir fila en `index.md`, QR |
| Cliente nuevo (variante B) | anadir su correo en la politica de Access |
| Cambia el nombre del repo o el dominio | regenerar QR afectados |

**Regla de oro:** nunca metas contrasenas, claves de acceso ni datos del cliente
en la ficha. Si el cliente exige privacidad, variante B.
