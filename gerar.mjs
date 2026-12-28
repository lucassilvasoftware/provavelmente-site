// Gera o site em docs/ a partir de dados.json. Uso: node gerar.mjs
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { createHash } from 'node:crypto'
const raiz = new URL('.', import.meta.url)
const d = JSON.parse(readFileSync(new URL('dados.json', raiz), 'utf8'))
const e = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`)
// o endereço muda quando o arquivo muda, para o navegador não usar a cópia antiga
const versao = nome => `/${nome}?v=${createHash('sha256').update(readFileSync(new URL('docs/' + nome, raiz))).digest('hex').slice(0, 8)}`
const grava = (nome, txt) => writeFileSync(new URL('docs/' + nome, raiz), txt)
mkdirSync(new URL('docs/fontes/', raiz), { recursive: true })

const ondas = `<svg viewBox="0 0 48 32" class="ondas" aria-hidden="true"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>`
const cara = `<svg class="cara" viewBox="-50 -50 100 100" aria-hidden="true"><circle r="47" fill="#FBFAF6" stroke="#0F1418" stroke-width="4"/><circle cx="-17" cy="-10" r="17" fill="#fff" stroke="#0F1418" stroke-width="3.6"/><circle cx="19" cy="-12" r="12" fill="#fff" stroke="#0F1418" stroke-width="3.6"/><circle class="olho" data-x="-17" data-y="-10" data-r="9" r="6" cx="-24" cy="-4" fill="#0F1418"/><circle class="olho" data-x="19" data-y="-12" data-r="5" r="5.5" cx="24" cy="-15" fill="#0F1418"/><path d="M-20 24Q-8 14 2 23T24 19" fill="none" stroke="#0F1418" stroke-width="4.6" stroke-linecap="round"/></svg>`

const pagina = ({ titulo, desc, caminho, corpo, classe = '', script = '', dados = '' }) => `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${e(titulo)}</title>
<meta name="description" content="${e(desc)}">
<script>if(location.pathname.endsWith(".html"))history.replaceState(null,"",location.pathname.replace(/(index)?\\.html$/,"")+location.search+location.hash)</script>
<meta name="theme-color" content="#E0793A">
<link rel="canonical" href="https://${d.dominio}/${caminho}">
<meta property="og:title" content="${e(titulo)}">
<meta property="og:description" content="${e(desc)}">
<meta property="og:image" content="https://${d.dominio}${versao('img/compartilhar.jpg')}">
<meta property="og:site_name" content="provavelmente">
<meta property="og:type" content="website">
<meta property="og:url" content="https://${d.dominio}/${caminho}">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icone.png">
<link rel="apple-touch-icon" href="/img/icone.png">
<link rel="preload" href="/letra.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="${versao('estilo.css')}">
${dados}</head>
<body class="${classe}">
${corpo}
<footer class="preto"><div class="largo rodape">
<a class="marca" href="/">${ondas}provavelmente</a>
<nav aria-label="Rodapé"><a href="${d.instagram.url}">Instagram</a><a href="${e(d.youtube.url)}">YouTube</a><a href="${e(d.twitter.url)}">Twitter</a><a href="/fontes/">Fontes</a>${d.newsletter.formulario_kit ? '<a href="/privacidade">Privacidade</a>' : ''}<a href="mailto:${d.email}" data-copia="${d.email}" title="Copiar e-mail">${d.email}</a></nav>
</div></footer>
<script src="${versao('copiar.js')}"></script>
${script}
</body>
</html>
`

const linkVideo = v => v.url
  ? `<a class="botao" href="${e(v.url)}">Assistir ao vídeo</a>`
  : `<p class="aviso">${e(v.enquanto_nao_tem)}</p>`

const totalFontes = v => new Set([...v.fontes, ...(v.termos || []).flatMap(t => t.fontes)].map(f => f.url)).size
const ancora = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-')
const dicionario = ts => `<h2>As palavras do vídeo</h2>
<dl class="termos">${ts.map(t => `<div id="${ancora(t.termo)}"><dt>${e(t.termo)}</dt><dd>${e(t.definicao)}</dd><dd class="fonte">Fonte: ${t.fontes.map(f => `<a href="${e(f.url)}">${e(f.nome)}</a>`).join(' e ')}</dd></div>`).join('')}</dl>`

const cartaoFontes = v => `<li><a href="/fontes/${v.slug}"><img src="/img/${v.imagem}" alt="" loading="lazy"><span><small>${e(v.tipo)}</small><b>${e(v.curto)}</b><span>${totalFontes(v)} fontes</span></span></a></li>`

// ---------- newsletter ----------
// Sem o número do formulário do Kit em dados.json, o cadastro não aparece e as páginas dele não existem.
const formulario = d.newsletter.formulario_kit
const secaoNewsletter = formulario ? `<section class="laranja" id="newsletter"><div class="largo dupla">
<div><h2>30 dias para ter um projeto de IA para mostrar</h2>
<p>Um guia em PDF e um projeto de verdade: código, 50 mensagens de teste e a resposta certa de cada uma. Você roda, vê onde a IA erra e melhora.</p></div>
<form class="cadastro" action="https://app.kit.com/forms/${e(formulario)}/subscriptions" method="post">
<label for="email">Seu e-mail</label>
<input id="email" name="email_address" type="email" autocomplete="email" required placeholder="voce@exemplo.com">
<button class="botao" type="submit">Quero o projeto</button>
<p class="nota">É de graça. Você também passa a receber a newsletter: uma notícia de IA por semana, explicada sem hype. Para sair, é um clique. <a href="/privacidade">Como eu cuido do seu e-mail</a>.</p>
</form>
</div></section>` : `<section class="laranja" id="newsletter"><div class="largo">
<h2>A newsletter ainda não existe</h2>
<p>A ideia é uma notícia de IA por semana, explicada sem hype. Se quiser receber a primeira, me manda um e-mail e eu te aviso quando sair.</p>
<a class="botao" href="mailto:${d.email}?subject=${encodeURIComponent('Quero receber a newsletter')}">Quero receber</a>
<p class="nota">Abre o seu e-mail. Se não abrir, escreve para ${d.email}.</p>
</div></section>`

// ---------- início ----------
// diz ao Google o nome do site e quais perfis são dele
const quemSomos = {
  '@context': 'https://schema.org',
  '@graph': [
    { '@type': 'WebSite', name: 'provavelmente', alternateName: ['provavelmente.ia', d.dominio], url: `https://${d.dominio}/`, inLanguage: 'pt-BR' },
    { '@type': 'Organization', name: 'provavelmente', url: `https://${d.dominio}/`, logo: `https://${d.dominio}/img/icone.png`, description: d.descricao, email: d.email, sameAs: [d.instagram.url, d.youtube.url, d.twitter.url] }
  ]
}
const v = d.videos.find(x => x.slug === d.video_em_destaque)
const capa = `<img src="/img/${v.imagem}" alt="${e(v.alt)}" width="1280" height="720">`
grava('index.html', pagina({
  titulo: 'provavelmente: inteligência artificial explicada sem hype', desc: d.descricao, caminho: '', classe: 'inicio',
  dados: `<script type="application/ld+json">${JSON.stringify(quemSomos).replace(/</g, '\\u003c')}</script>\n`,
  corpo: `<header class="laranja capa"><div class="largo">
<a class="marca" href="/">${ondas}provavelmente</a>
<h1><span class="tag clara">Aprende IA</span> <span class="tag escura">pra não ficar</span> <span class="tag escura">com cara</span> <span class="tag escura">de idiota</span></h1>
<div class="homem">${cara}<img src="/img/terno.webp" alt="" width="845" height="900"></div>
</div></header>
<main>
<section class="papel"><div class="largo dupla estreia">
<div class="video">${v.url ? `<a href="${e(v.url)}">${capa}<svg class="play" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="32"/><path d="M26 20l20 12-20 12z"/></svg></a>` : capa}</div>
<div class="texto"><h2>${e(v.titulo)}</h2>${linkVideo(v)}<p><a href="/fontes/${v.slug}">${v.termos ? 'Ver as palavras e as fontes do vídeo' : 'Ver as fontes do vídeo'}</a></p></div>
</div>
<div class="largo canais">
<a class="canal" href="${d.instagram.url}"><b>Instagram</b><span>${e(d.instagram.nome)}</span></a>
<a class="canal" href="${e(d.youtube.url)}"><b>YouTube</b><span>${e(d.youtube.nome)}</span></a>
<a class="canal" href="${e(d.twitter.url)}"><b>Twitter</b><span>${e(d.twitter.nome)}</span></a>
<a class="canal" href="mailto:${d.email}" data-copia="${d.email}" title="Copiar e-mail"><b>Contato</b><span>${d.email}</span></a>
</div></section>
<section class="preto"><div class="largo dupla maquina">
<div><h2 id="pergunta" aria-live="polite">A IA tem certeza do que está falando?</h2><button id="outra" class="botao" type="button">Fazer outra pergunta</button></div>
<div><div id="barras" class="barras">
<div class="barra ganhou"><span>provavelmente</span><i style="--p:91"></i><span>91%</span></div>
<div class="barra"><span>sim</span><i style="--p:9"></i><span>9%</span></div>
<div class="barra"><span>não</span><i style="--p:0"></i><span>0%</span></div>
</div><p class="nota">Porcentagens de brincadeira. As de verdade estão nos vídeos.</p></div>
</div></section>
<section class="papel"><div class="largo">
<h2>De onde eu tirei isso</h2><p>Cada vídeo tem uma página com as fontes. Pode conferir.</p>
<ul class="lista">${d.videos.map(cartaoFontes).join('')}</ul>
</div></section>
${secaoNewsletter}
</main>`,
  script: `<script src="${versao('inicio.js')}"></script>`
}))

// ---------- fontes ----------
const topo = `<header class="laranja topo"><div class="largo"><a class="marca" href="/">${ondas}provavelmente</a></div></header>`
const listaFontes = pagina({
  titulo: 'Fontes dos vídeos | provavelmente', desc: 'As fontes e os créditos de cada vídeo da provavelmente.', caminho: 'fontes/',
  corpo: `${topo}<main class="papel"><div class="largo"><h1>Fontes dos vídeos</h1><ul class="lista">${d.videos.map(cartaoFontes).join('')}</ul></div></main>`
})
grava('fontes/index.html', listaFontes)
grava('fontes.html', listaFontes) // endereço antigo
for (const x of d.videos) grava(`fontes/${x.slug}.html`, pagina({
  titulo: `${x.titulo_na_busca} | provavelmente`, desc: x.descricao_na_busca, caminho: 'fontes/' + x.slug,
  corpo: `${topo}<main class="papel"><article class="largo artigo">
<p><a href="/fontes/">Todas as fontes</a></p>
<h1>${e(x.titulo)}</h1>
<img class="ilustra" src="/img/${x.imagem}" alt="${e(x.alt)}">
${linkVideo(x)}
${x.resumo.map(p => `<p>${e(p)}</p>`).join('')}
${x.termos ? dicionario(x.termos) : ''}
<h2>${x.termos ? 'As histórias do vídeo' : 'Fontes'}</h2>
<ol class="refs">${x.fontes.map(f => `<li><a href="${e(f.url)}">${e(f.o_que)}</a><span>${e(f.onde)}</span></li>`).join('')}</ol>
${x.observacao ? `<p>${e(x.observacao)}</p>` : ''}
${x.fotos ? `<details><summary>Créditos das fotos</summary><p>Flickr, licença <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>, recortadas e editadas: ${e(x.fotos)}</p></details>` : ''}
<p>Achou um erro? Me avisa em <a href="mailto:${d.email}" data-copia="${d.email}" title="Copiar e-mail">${d.email}</a>.</p>
</article></main>`
}))

if (formulario) {
  const simples = (caminho, titulo, desc, corpo) => grava(caminho + '.html', pagina({ titulo: titulo + ' | provavelmente', desc, caminho, corpo: `${topo}<main class="papel"><div class="largo artigo">${corpo}</div></main>`, dados: caminho === 'privacidade' ? '' : '<meta name="robots" content="noindex">\n' }))
  simples('confere-seu-email', 'Confere seu e-mail', 'Falta confirmar o seu e-mail.', `<h1>Falta um clique</h1>
<p>Mandei um e-mail para você. Clica no botão que está nele e o projeto abre na hora.</p>
<p>Não chegou em alguns minutos? Olha no spam e na aba Promoções. Se estiver lá, marca como “não é spam”, para os próximos chegarem.</p>`)
  simples('plano', 'Seu projeto de IA', 'O guia em PDF e os arquivos do projeto.', `<h1>Pronto, é seu</h1>
<p>Baixa os dois. O guia explica o caminho, e o projeto tem os arquivos que você vai rodar.</p>
<p class="baixar"><a class="botao" href="/plano-30-dias.pdf" download>Baixar o guia (PDF)</a> <a class="botao" href="/leitor-de-pedidos.zip" download>Baixar o projeto (ZIP)</a></p>
<h2>Comece por aqui</h2>
<p>Abre no computador, extrai o ZIP e roda o teste sem IA. Não precisa de conta nem de chave. Ele acerta 22 de 50, e o seu trabalho é passar disso.</p>
<p>No celular dá para ler o guia, mas o projeto precisa de um computador.</p>`)
  simples('privacidade', 'Privacidade', 'O que a provavelmente faz com o seu e-mail.', `<h1>Como eu cuido do seu e-mail</h1>
<p>Quem cuida dos dados é a provavelmente. Para qualquer pedido, escreve para <a href="mailto:${d.email}">${d.email}</a>.</p>
<h2>O que eu guardo e para quê</h2>
<p>O seu e-mail, para mandar o projeto e uma newsletter por semana. Também ficam registrados a data do cadastro, a confirmação e dados de uso dos e-mails, como abertura e clique.</p>
<p>Eu só mando porque você pediu e confirmou. Não vendo nem empresto a lista.</p>
<h2>Onde fica</h2>
<p>No <a href="https://kit.com/privacy">Kit</a>, o serviço que envia os e-mails. É uma empresa dos Estados Unidos, então os dados ficam fora do Brasil.</p>
<h2>Por quanto tempo</h2>
<p>Enquanto você estiver na lista. Todo e-mail tem um link para sair.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir para ver, corrigir ou apagar os seus dados e desistir quando quiser, de graça. Se achar que eu não resolvi, pode reclamar com a <a href="https://www.gov.br/anpd/">ANPD</a>.</p>
<p>O cadastro não é para crianças.</p>`)
}

grava('404.html', pagina({
  titulo: 'Página não encontrada | provavelmente', desc: d.descricao, caminho: '404',
  corpo: `${topo}<main class="papel"><div class="largo"><h1>Essa página provavelmente não existe</h1><p><a class="botao" href="/">Voltar para o início</a></p></div></main>`
}))
grava('CNAME', d.dominio + '\n')
grava('.nojekyll', '')
grava('robots.txt', `User-agent: *\nAllow: /\nSitemap: https://${d.dominio}/sitemap.xml\n`)
grava('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${['', 'fontes/', ...(formulario ? ['privacidade'] : []), ...d.videos.map(x => 'fontes/' + x.slug)].map(u => `<url><loc>https://${d.dominio}/${u}</loc></url>`).join('')}</urlset>\n`)
console.log('Site gerado:', d.videos.length, 'páginas de fontes')
