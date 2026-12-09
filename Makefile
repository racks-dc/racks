PY ?= python3
BASE ?= https://racks.midominio.es

.PHONY: build serve qr allqr deploy-cf clean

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
