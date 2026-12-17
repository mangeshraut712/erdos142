#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
pdfinfo ../note.pdf | grep Pages
pdftotext -layout ../note.pdf text.txt
pdftoppm -scale-to 545 -png ../note.pdf page
~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python - <<'PY'
from PIL import Image
from glob import glob
pages=[Image.open(f) for f in sorted(glob('page-*.png'))]
w,h=pages[0].size
dst=Image.new('RGB',((w+4)*2,(h+4)*((len(pages)+1)//2)),'grey')
for i,p in enumerate(pages):
    dst.paste(p,((i%2)*(w+4),(i//2)*(h+4)))
dst.save("preview.png")
PY
