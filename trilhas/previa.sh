#!/bin/sh
# Refaz as três páginas do guia que aparecem na página inicial. Rodar depois de gerar.py.
# Uso: sh trilhas/previa.sh   (níveis, mapa e um assunto)
cd "$(dirname "$0")/.." || exit 1
t=$(mktemp -d)
for x in niveis:9 mapa:10 assunto:20; do
  pdftoppm -r 200 -f "${x#*:}" -l "${x#*:}" -png -singlefile docs/trilhas-de-carreira-em-ia.pdf "$t/p"
  convert "$t/p.png" -resize '1000x1595!' -quality 80 "docs/img/previa-${x%:*}.webp"
done
rm -r "$t"
