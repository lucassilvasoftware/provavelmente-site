#!/bin/sh
# Gera o PDF e o zip que a página /plano entrega. Precisa do Google Chrome e do zip.
cd "$(dirname "$0")"
google-chrome --headless --no-pdf-header-footer --print-to-pdf=../docs/plano-30-dias.pdf "file://$PWD/plano.html"
# junta os arquivos do projeto no zip que a página /plano entrega
rm -f ../docs/leitor-de-pedidos.zip
zip -qrX ../docs/leitor-de-pedidos.zip projeto -x '*/chave.txt' '*/erros.csv' '*/__pycache__/*'
