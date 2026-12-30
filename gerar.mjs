// Gera o site em docs/ a partir de dados.json. Uso: node gerar.mjs
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { createHash } from 'node:crypto'
const raiz = new URL('.', import.meta.url)
const d = JSON.parse(readFileSync(new URL('dados.json', raiz), 'utf8'))
// um vídeo curto pode usar as palavras já explicadas no dicionário do vídeo longo
const palavras = d.videos.flatMap(x => x.termos || [])
for (const x of d.videos) if (x.usa_termos) x.termos = x.usa_termos.map(n => palavras.find(t => t.termo === n) ?? (() => { throw new Error('palavra sem definição: ' + n) })())
// tudo o que tem página de fontes, do mais novo para o mais antigo
const tudo = [...d.videos, ...d.tweets].sort((a, b) => b.saiu.localeCompare(a.saiu))
d.videos.sort((a, b) => b.saiu.localeCompare(a.saiu))
const grupos = [['reels', 'Reels', 'Reel'], ['youtube', 'YouTube', 'Vídeo longo'], ['twitter', 'Twitter', 'Tweet']]
const grupo = v => grupos.find(g => g[2] === v.tipo)?.[0] ?? (() => { throw new Error('tipo sem grupo no filtro: ' + v.tipo) })()
const e = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`)
// o endereço muda quando o arquivo muda, para o navegador não usar a cópia antiga
const versao = nome => `/${nome}?v=${createHash('sha256').update(readFileSync(new URL('docs/' + nome, raiz))).digest('hex').slice(0, 8)}`
const grava = (nome, txt) => writeFileSync(new URL('docs/' + nome, raiz), txt)
// grava /nome e /nome/, para o endereço com barra no fim também abrir
const gravaDois = (nome, txt) => { mkdirSync(new URL(`docs/${nome}/`, raiz), { recursive: true }); grava(nome + '.html', txt); grava(nome + '/index.html', txt) }
mkdirSync(new URL('docs/fontes/', raiz), { recursive: true })

const ondas = `<svg viewBox="0 0 48 32" class="ondas" aria-hidden="true"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>`
const cara = `<svg class="cara" viewBox="-50 -50 100 100" aria-hidden="true"><circle r="47" fill="#FBFAF6" stroke="#0F1418" stroke-width="4"/><circle cx="-17" cy="-10" r="17" fill="#fff" stroke="#0F1418" stroke-width="3.6"/><circle cx="19" cy="-12" r="12" fill="#fff" stroke="#0F1418" stroke-width="3.6"/><circle class="olho" data-x="-17" data-y="-10" data-r="9" r="6" cx="-24" cy="-4" fill="#0F1418"/><circle class="olho" data-x="19" data-y="-12" data-r="5" r="5.5" cx="24" cy="-15" fill="#0F1418"/><path d="M-20 24Q-8 14 2 23T24 19" fill="none" stroke="#0F1418" stroke-width="4.6" stroke-linecap="round"/></svg>`

// logos das redes: Simple Icons (CC0)
const logo = d => `<svg class="logo" viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`
const logos = {
  instagram: logo('M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077'),
  youtube: logo('M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z'),
  twitter: logo('M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z'),
  email: '<svg class="logo traco" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="M3 7l9 6.5L21 7"/></svg>'
}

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
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/icone.png">
<link rel="preload" href="/letra.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="${versao('estilo.css')}">
${dados}</head>
<body class="${classe}">
${corpo}
<footer class="preto"><div class="largo rodape">
<a class="marca" href="/">${ondas}provavelmente</a>
<nav class="redes" aria-label="Redes sociais"><a href="${e(d.instagram.url)}" aria-label="Instagram" title="Instagram">${logos.instagram}</a><a href="${e(d.youtube.url)}" aria-label="YouTube" title="YouTube">${logos.youtube}</a><a href="${e(d.twitter.url)}" aria-label="Twitter" title="Twitter">${logos.twitter}</a></nav>
<nav class="links" aria-label="Rodapé"><a href="/fontes/">Fontes</a>${d.newsletter.formulario_kit ? '<a href="/privacidade">Privacidade</a>' : ''}<a href="mailto:${d.email}" data-copia="${d.email}" title="Copiar e-mail">${d.email}</a></nav>
</div></footer>
<script src="${versao('copiar.js')}"></script>
${script}
</body>
</html>
`

const linkVideo = v => v.url
  ? `<a class="botao" href="${e(v.url)}">${e(v.botao || 'Assistir ao vídeo')}</a>`
  : `<p class="aviso">${e(v.enquanto_nao_tem)}</p>`

const totalFontes = v => new Set([...v.fontes, ...(v.termos || []).flatMap(t => t.fontes)].map(f => f.url)).size
const ancora = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-')
const dicionario = ts => `<h2>As palavras do vídeo</h2>
<dl class="termos">${ts.map(t => `<div id="${ancora(t.termo)}"><dt>${e(t.termo)}</dt><dd>${e(t.definicao)}</dd><dd class="fonte">Fonte: ${t.fontes.map(f => `<a href="${e(f.url)}">${e(f.nome)}</a>`).join(' e ')}</dd></div>`).join('')}</dl>`

const cartaoFontes = v => `<li class="${[v.termos && !v.usa_termos ? 'deitada' : '', v.slug === d.video_em_destaque ? 'destaque' : ''].join(' ').trim()}" data-grupo="${grupo(v)}"><a href="/fontes/${v.slug}">${v.imagem ? `<img src="/img/${v.imagem}" alt="" loading="lazy">` : `<span class="selo" aria-hidden="true"><i>${e(v.selo[0])}</i><b>${e(v.selo[1])}</b></span>`}<span><small>${e(v.tipo)}</small><b>${e(v.curto)}</b><span>${totalFontes(v)} ${totalFontes(v) === 1 ? 'fonte' : 'fontes'}</span></span></a></li>`

// ---------- newsletter ----------
// Sem o número do formulário do Kit em dados.json, o cadastro não aparece e as páginas dele não existem.
const formulario = d.newsletter.formulario_kit
// versão curta, para a primeira tela
const cadastroCurto = (id, titulo, texto = '') => formulario ? `<form class="cadastro curto" action="https://app.kit.com/forms/${e(formulario)}/subscriptions" method="post">
<label for="${id}">${titulo}</label>${texto ? `<p class="promessa">${texto}</p>` : ''}
<div class="campos"><input id="${id}" name="email_address" type="email" autocomplete="email" required placeholder="Seu e-mail">
<button class="botao" type="submit">Quero o guia</button></div>
<p class="nota"><b>Totalmente grátis.</b> O PDF abre na hora. <a href="/privacidade">Privacidade</a></p>
</form>` : ''
const cadastro = id => `<form class="cadastro" action="https://app.kit.com/forms/${e(formulario)}/subscriptions" method="post">
<label for="${id}">Seu e-mail</label>
<input id="${id}" name="email_address" type="email" autocomplete="email" required placeholder="voce@exemplo.com">
<button class="botao" type="submit">Quero o guia de graça</button>
<p class="nota"><b>Totalmente grátis, sem cartão.</b> O PDF abre na hora. A minha newsletter sobre IA é opcional: você só entra se confirmar pelo e-mail. <a href="/privacidade">Como eu cuido do seu e-mail</a>.</p>
</form>`
const folha = (nome, alt) => `<img src="/img/guia-${nome}.webp" alt="${alt}" width="640" height="1021" loading="lazy">`
// três páginas do PDF, geradas por trilhas/previa.sh
const paginasDoGuia = [['niveis', 'Você acha o seu nível'], ['mapa', 'Vê o caminho inteiro'], ['assunto', 'E estuda cada assunto com exemplo e fonte']]
const previa = formulario ? `<section class="papel previa"><div class="largo">
<h2>Por dentro do guia</h2><p>São 67 páginas em PDF. Toque em uma destas três para ler.</p>
<ul>${paginasDoGuia.map(([n, t]) => `<li><a href="/img/previa-${n}.webp"><img src="/img/previa-${n}.webp" alt="Página do guia: ${t.toLowerCase()}" width="1000" height="1595" loading="lazy"><b>${t}</b></a></li>`).join('')}</ul>
<p class="todas"><a class="botao" href="#email-topo">Quero o guia</a></p>
</div></section>` : ''
const secaoNewsletter = formulario ? `<section class="laranja" id="newsletter"><div class="largo dupla">
<div><h2>Quer trabalhar com IA e não sabe o que estudar?</h2>
<p>Eu montei um guia de Engenharia de IA em PDF, totalmente grátis. Tem uma leitura de 25 minutos para quem é curioso e, para quem quer a carreira, a ordem dos assuntos, onde estudar de graça e o que vale pagar.</p>
<p><a href="/guia">Ver as 7 etapas</a></p></div>
${cadastro('email')}
</div></section>` : `<section class="laranja" id="newsletter"><div class="largo">
<h2>A newsletter ainda não existe</h2>
<p>Se quiser receber quando ela sair, me mande um e-mail e eu te aviso.</p>
<a class="botao" href="mailto:${d.email}?subject=${encodeURIComponent('Quero receber a newsletter')}">Quero receber</a>
<p class="nota">Abre o seu e-mail. Se não abrir, escreva para ${d.email}.</p>
</div></section>`

// ---------- início ----------
// diz ao Google o nome do site e quais perfis são dele
const quemSomos = {
  '@context': 'https://schema.org',
  '@graph': [
    { '@type': 'WebSite', name: 'provavelmente', alternateName: ['lucasprovavelmente', d.dominio], url: `https://${d.dominio}/`, inLanguage: 'pt-BR' },
    { '@type': 'Organization', name: 'provavelmente', url: `https://${d.dominio}/`, logo: `https://${d.dominio}/img/icone.png`, description: d.descricao, email: d.email, sameAs: [d.instagram.url, d.youtube.url, d.twitter.url] }
  ]
}
const v = d.videos.find(x => x.slug === d.video_em_destaque)
const capa = `<img src="/img/${v.imagem}" alt="${e(v.alt)}" width="1280" height="720">`
grava('index.html', pagina({
  titulo: 'provavelmente: inteligência artificial explicada sem hype', desc: d.descricao, caminho: '', classe: 'inicio',
  dados: `<script type="application/ld+json">${JSON.stringify(quemSomos).replace(/</g, '\\u003c')}</script>\n`,
  corpo: `<header class="laranja capa${formulario ? ' com-cadastro' : ''}"><div class="largo">
<a class="marca" href="/">${ondas}provavelmente</a>
<h1><span class="tag clara">Aprenda IA</span> <span class="liga">pra não ficar com</span> <span class="tag escura">cara de idiota</span></h1>
<div class="homem">${cara}<img src="/img/terno.webp" alt="" width="845" height="900"></div>
${cadastroCurto('email-topo', 'Guia grátis de Engenharia de IA', 'Como se tornar um engenheiro de IA: 7 etapas, 28 assuntos e fontes gratuitas.')}
</div></header>
<main>
${previa}
<section class="papel"><div class="largo dupla estreia">
<div class="video">${v.url ? `<a href="${e(v.url)}">${capa}<svg class="play" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="32"/><path d="M26 20l20 12-20 12z"/></svg></a>` : capa}</div>
<div class="texto"><h2>${e(v.titulo)}</h2>${linkVideo(v)}<p><a href="/fontes/${v.slug}">${v.termos ? 'Ver as palavras e as fontes do vídeo' : 'Ver as fontes do vídeo'}</a></p></div>
</div>
<div class="largo canais">
<a class="canal" href="${d.instagram.url}">${logos.instagram}<b>Instagram</b><span>${e(d.instagram.nome)}</span></a>
<a class="canal" href="${e(d.youtube.url)}">${logos.youtube}<b>YouTube</b><span>${e(d.youtube.nome)}</span></a>
<a class="canal" href="${e(d.twitter.url)}">${logos.twitter}<b>Twitter</b><span>${e(d.twitter.nome)}</span></a>
<a class="canal" href="mailto:${d.email}" data-copia="${d.email}" title="Copiar e-mail">${logos.email}<b>Contato</b><span>${d.email}</span></a>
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
<ul class="lista fila">${d.videos.slice(0, 4).map(cartaoFontes).join('')}</ul>
${d.videos.length > 4 ? '<p class="todas"><a class="botao" href="/fontes/">Ver todas as fontes</a></p>' : ''}
</div></section>
${secaoNewsletter}
</main>`,
  script: `<script src="${versao('inicio.js')}"></script>`
}))

// ---------- fontes ----------
const topo = `<header class="laranja topo"><div class="largo"><a class="marca" href="/">${ondas}provavelmente</a></div></header>`
const listaFontes = pagina({
  titulo: 'Fontes dos vídeos e tweets | provavelmente', desc: 'As fontes de cada vídeo e de cada tweet da provavelmente, para você conferir.', caminho: 'fontes/',
  corpo: `${topo}<main class="papel"><div class="largo"><h1>Fontes</h1>
<div class="filtro" role="group" aria-label="Filtrar as fontes" hidden>${[['', 'Tudo', tudo.length], ...grupos.map(([id, nome]) => [id, nome, tudo.filter(x => grupo(x) === id).length])].map(([id, nome, n]) => `<button type="button" data-filtro="${id}" aria-pressed="${!id}">${nome} <span>${n}</span></button>`).join('')}</div>
<ul class="lista">${tudo.map(cartaoFontes).join('')}</ul></div></main>`,
  script: `<script src="${versao('filtro.js')}"></script>`
})
grava('fontes/index.html', listaFontes)
grava('fontes.html', listaFontes) // endereço antigo
const dia = s => s.slice(0, 10).split('-').reverse().join('/')
for (const x of tudo) grava(`fontes/${x.slug}.html`, pagina({
  titulo: `${x.titulo_na_busca} | provavelmente`, desc: x.descricao_na_busca, caminho: 'fontes/' + x.slug,
  corpo: `${topo}<main class="papel"><article class="largo artigo">
<p><a href="/fontes/">Todas as fontes</a></p>
<h1>${e(x.titulo)}</h1>
${x.texto ? `<blockquote class="tweet">${logos.twitter}${x.texto.map(p => `<p>${e(p)}</p>`).join('')}<footer>${e(d.twitter.nome)}, ${dia(x.saiu)}</footer></blockquote>` : `<img class="ilustra" src="/img/${x.imagem}" alt="${e(x.alt)}">`}
${linkVideo(x)}
${(x.resumo || []).map(p => `<p>${e(p)}</p>`).join('')}
${x.termos ? dicionario(x.termos) : ''}
<h2>${x.termos && !x.usa_termos ? 'As histórias do vídeo' : 'Fontes'}</h2>
<ol class="refs">${x.fontes.map(f => `<li><a href="${e(f.url)}">${e(f.o_que)}</a><span>${e(f.onde)}</span></li>`).join('')}</ol>
${x.observacao ? `<p>${e(x.observacao)}</p>` : ''}
${Array.isArray(x.fotos) ? `<h2>Créditos das fotos</h2><p>Todas do Flickr, com licença <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>. Foram recortadas e editadas para o vídeo.</p>
<ol class="refs">${x.fotos.map(f => `<li><a href="${e(f.url)}">${e(f.autor)}</a><span>${e(f.titulo)}</span></li>`).join('')}</ol>` : x.fotos ? `<details><summary>Créditos das fotos</summary><p>Flickr, licença <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>, recortadas e editadas: ${e(x.fotos)}</p></details>` : ''}
${x.creditos ? `<p class="creditos">${e(x.creditos)}</p>` : ''}
<p>Achou um erro? Me avise em <a href="mailto:${d.email}" data-copia="${d.email}" title="Copiar e-mail">${d.email}</a>.</p>
</article></main>`
}))

if (formulario) {
  const simples = (caminho, titulo, desc, corpo) => gravaDois(caminho, pagina({ titulo: titulo + ' | provavelmente', desc, caminho, corpo: `${topo}<main class="papel"><div class="largo artigo">${corpo}</div></main>`, dados: ['privacidade', 'precos', 'versoes'].includes(caminho) ? '' : '<meta name="robots" content="noindex">\n' }))
  // Para onde o Kit manda quem acabou de se cadastrar. A confirmação da newsletter não é condição para o guia.
  const pdf = versao('trilhas-de-carreira-em-ia.pdf')
  const pronto = `<h1>Seu guia está pronto!</h1>
<p>67 páginas para aprender IA no seu ritmo.</p>
<p class="baixar"><a class="botao" href="${pdf}" download="guia-engenheiro-de-ia-provavelmente.pdf">Baixar o guia (PDF)</a></p>
<p>Não baixou? <a href="${pdf}">Abra o guia por aqui</a>.</p>
<p>Comece pela página 3 e escolha o caminho que combina com você.</p>
<p>Enviamos também um link para o seu <span class="junto">e-mail.</span> Se não chegar, olhe no spam e na aba Promoções.</p>
<section class="opcional"><h2>Quer a newsletter também?</h2>
<p>É opcional, e o guia já é seu de qualquer jeito. Para receber os meus <span class="junto">e-mails</span> sobre IA, toque no botão de confirmar que está no <span class="junto">e-mail</span> que enviamos.</p></section>`
  simples('seu-guia', 'Seu guia', 'O guia em PDF.', pronto)
  simples('confere-seu-email', 'Seu guia', 'O guia em PDF.', pronto) // endereço antigo
  simples('newsletter-confirmada', 'Newsletter confirmada', 'Sua inscrição na newsletter está confirmada.', `<h1>Pronto, você está na newsletter</h1>
<p>Quando eu escrever sobre IA, chega no seu e-mail. Para sair, é um clique no fim de qualquer mensagem.</p>
<p class="baixar"><a class="botao" href="/seu-guia">Abrir o guia</a></p>`)
  simples('precos', 'Preços e certificados do guia', 'Quanto custam os livros, cursos e certificados do guia de engenharia de IA.', readFileSync(new URL('paginas/precos.html', raiz), 'utf8'))
  simples('versoes', 'Versões do guia', 'O que mudou em cada versão do guia de engenharia de IA.', readFileSync(new URL('paginas/versoes.html', raiz), 'utf8'))
  simples('privacidade', 'Privacidade', 'O que a provavelmente faz com o seu e-mail.', `<h1>Como eu cuido do seu e-mail</h1>
<p>Quem cuida dos dados é a provavelmente. Para qualquer pedido, escreva para <a href="mailto:${d.email}">${d.email}</a>.</p>
<h2>O que eu guardo e para quê</h2>
<p>O seu e-mail, para mandar o link do guia. Se você confirmar a inscrição, ele serve também para a newsletter sobre IA, sem frequência fixa. Também ficam registrados a data do cadastro, a confirmação e dados de uso dos e-mails, como abertura e clique.</p>
<p>O guia não depende da newsletter. Quem não confirma pelo e-mail não recebe a newsletter. Não vendo nem empresto a lista.</p>
<h2>Onde fica</h2>
<p>No <a href="https://kit.com/privacy">Kit</a>, o serviço que envia os e-mails. É uma empresa dos Estados Unidos, então os dados ficam fora do Brasil.</p>
<h2>Por quanto tempo</h2>
<p>Enquanto você estiver na lista. Todo e-mail tem um link para sair. Se você não confirmar a newsletter, o seu e-mail continua registrado no Kit até você pedir para apagar.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir para ver, corrigir ou apagar os seus dados e desistir quando quiser, de graça. Se achar que eu não resolvi, pode reclamar com a <a href="https://www.gov.br/anpd/">ANPD</a>.</p>
<p>O cadastro não é para crianças.</p>`)
}

// ---------- por onde começar ----------
const guia = JSON.parse(readFileSync(new URL('guia.json', raiz), 'utf8'))
gravaDois('guia', pagina({
  titulo: 'Como se tornar um engenheiro de IA: guia grátis | provavelmente', desc: 'O que estudar para trabalhar com IA, dos fundamentos à engenharia de IA: 7 etapas, 28 assuntos e fontes gratuitas.', caminho: 'guia', classe: 'guia',
  corpo: `<header class="laranja topo"><div class="largo"><a class="marca" href="/">${ondas}provavelmente</a></div></header>
<main>
<section class="laranja abre"><div class="largo">
<div class="chamada"><h1>Como se tornar um engenheiro de&nbsp;IA: guia&nbsp;grátis</h1>${formulario ? '' : '<p class="gratis">Totalmente grátis</p>'}${cara}</div>
${cadastroCurto('email-topo', 'Baixe o PDF completo agora', 'Um guia de estudos e carreira: 7 etapas, 28 assuntos e fontes gratuitas.')}
<div class="comeco" id="comeco"><h2>As sete etapas estão logo abaixo</h2><p>Nunca programou? Comece pela primeira. Já programa? Vá para a segunda.</p></div>
</div></section>
<section class="papel"><div class="largo">
<h2>O caminho inteiro</h2><p id="conta">Toque numa etapa para ver o que fazer.</p>
<div class="etapas">${guia.etapas.map((x, i) => `<details id="etapa-${i + 1}"><summary><b>${i + 1}</b><span>${e(x.nome)}<small>${e(x.tema)}</small></span></summary><div>
<p><b>Você vai conseguir:</b> ${e(x.sabe[0].toLowerCase() + x.sabe.slice(1))}</p>
<p><b>Primeira tarefa:</b> ${e(x.tarefa)}</p>
<p><b>Deu certo quando:</b> ${e(x.certo[0].toLowerCase() + x.certo.slice(1))}</p>
<p><b>Projeto do fim da etapa:</b> ${e(x.projeto[0].toLowerCase() + x.projeto.slice(1))}</p>
<p><a href="${e(x.url)}" target="_blank" rel="noopener">${e(x.fonte)}</a><br><small>${e(x.sobre)}</small></p>
<label hidden><input type="checkbox"> Já sei fazer isso</label></div></details>`).join('')}</div>
</div></section>
${formulario ? `<section class="laranja" id="receber"><div class="largo dupla">
<div><h2>Leve o guia completo de Engenharia de IA</h2><p>Aqui está só o começo de cada etapa. O PDF tem os 28 assuntos, os links para estudar, o que vale pagar e quais certificados fazer.</p>${cadastro('email')}</div>
<div class="leque" aria-hidden="true">${folha('certificados', '')}${folha('diagrama', '')}${folha('capa', '')}</div>
</div></section>` : secaoNewsletter}
</main>`,
  script: `<script type="application/json" id="dados-guia">${JSON.stringify(guia).replace(/</g, '\\u003c')}</script>
<script src="${versao('inicio.js')}"></script><script src="${versao('guia.js')}"></script>`
}))

grava('404.html', pagina({
  titulo: 'Página não encontrada | provavelmente', desc: d.descricao, caminho: '404',
  corpo: `${topo}<main class="papel"><div class="largo"><h1>Essa página provavelmente não existe</h1><p><a class="botao" href="/">Voltar para o início</a></p></div></main>`
}))
grava('CNAME', d.dominio + '\n')
grava('.nojekyll', '')
grava('robots.txt', `User-agent: *\nAllow: /\nSitemap: https://${d.dominio}/sitemap.xml\n`)
grava('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${['', 'fontes/', 'guia', ...(formulario ? ['privacidade', 'precos', 'versoes'] : []), ...tudo.map(x => 'fontes/' + x.slug)].map(u => `<url><loc>https://${d.dominio}/${u}</loc></url>`).join('')}</urlset>\n`)
console.log('Site gerado:', d.videos.length, 'páginas de fontes')
