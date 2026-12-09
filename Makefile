# usa el venv del proyecto si existe (si no, python3 del sistema)
PY ?= $(shell test -x .venv/bin/python && echo .venv/bin/python || echo python3)
# datos locales (no versionado): racks.env con BASE=https://usuario.github.io/racks
-include racks.env
BASE ?= https://usuario.github.io/racks

.PHONY: venv build serve qr allqr deploy-cf clean indice check

venv:             ## crea .venv con segno + markdown
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

indice:           ## indice interno id -> cliente (no publicado)
	$(PY) tools/indice.py ver

check:            ## comprueba que ninguna ficha publicada lleva nombre de cliente
	$(PY) tools/indice.py check

build:            ## genera _site/ (HTML estatico)
	$(PY) tools/build_site.py

serve:            ## vista previa en http://localhost:8000
	$(PY) tools/build_site.py --serve

qr:               ## QR de un rack: make qr URL=https://... OUT=qr/a3
	$(PY) tools/genqr.py $(URL) --out $(OUT)

allqr:            ## QR de todos los racks/*.md usando BASE
	@for f in racks/rack-*.md; do \
	  id=$$(basename $$f .md); id=$${id#rack-}; \
	  $(PY) tools/genqr.py $(BASE)/$$id --out qr/$$id || exit 1; \
	done

deploy-cf: build  ## publica en Cloudflare Pages
	npx wrangler pages deploy _site

clean:
	rm -rf _site qr/*.svg qr/*.pdf
