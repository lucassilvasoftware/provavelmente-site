// Coloca no site as fontes de um Reel ou tweet que já saiu.
// Uso: node publicar.mjs <arquivo.json> [link do post]
// A imagem .webp fica ao lado do .json. Depois de publicar, confira e faça o commit.
import { readFileSync, writeFileSync, copyFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { execFileSync } from 'node:child_process'
const [arquivo, link] = process.argv.slice(2)
const raiz = import.meta.dirname
const dados = join(raiz, 'dados.json')
const d = JSON.parse(readFileSync(dados, 'utf8'))
const reel = JSON.parse(readFileSync(arquivo, 'utf8'))
if (link) Object.assign(reel, { url: link, botao: reel.texto ? 'Ver no Twitter' : 'Assistir ao Reel' })
// data e hora de Brasília, que decidem a ordem na lista
reel.saiu ||= new Date().toLocaleString('sv-SE', { timeZone: 'America/Sao_Paulo' }).replace(' ', 'T').slice(0, 16)
const lista = reel.texto ? d.tweets : d.videos
const i = lista.findIndex(v => v.slug === reel.slug)
if (i < 0) lista.unshift(reel)
else lista[i] = reel
if (reel.imagem) copyFileSync(join(dirname(arquivo), reel.imagem), join(raiz, 'docs/img', reel.imagem))
writeFileSync(dados, JSON.stringify(d, null, 2) + '\n')
execFileSync('node', [join(raiz, 'gerar.mjs')], { stdio: 'inherit' })
