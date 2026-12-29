# provavelmente.com

Site da provavelmente. Páginas estáticas, publicadas pelo GitHub Pages a partir da pasta `docs/`.

- `dados.json`: links, vídeos e fontes. É o arquivo que muda a cada vídeo novo.
- `gerar.mjs`: monta as páginas. Rode `node gerar.mjs` depois de mudar os dados.
- `docs/`: o site pronto. Estilo em `estilo.css`, interação em `inicio.js`.

Fotos com licença CC BY 2.0 estão creditadas na página de fontes de cada vídeo.

## Fontes de vídeos e tweets

Vídeos ficam em `videos` e tweets em `tweets`, dentro de `dados.json`. O campo `saiu` (data e hora de Brasília) decide a ordem, e o `tipo` (Reel, Vídeo longo ou Tweet) decide o filtro da página /fontes/. Para acrescentar um que já foi publicado: `node publicar.mjs <arquivo.json> [link do post]`.
