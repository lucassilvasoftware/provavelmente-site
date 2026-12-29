"""Gera docs/trilhas-de-carreira-em-ia.pdf. Precisa do Google Chrome.

O conteúdo da trilha fica em engenharia_ia.py. Os desenhos que abrem cada etapa ficam em desenhos.py.
Regra do visual: laranja abre etapa, creme é leitura, preto é desenho. Um assunto usa sempre a mesma ordem.
"""
import math, subprocess
from pathlib import Path
import engenharia_ia as T
from desenhos import DESENHOS, CARA

AQUI = Path(__file__).parent
PDF = AQUI.parent / "docs" / "trilhas-de-carreira-em-ia.pdf"
LOGO = '<svg class="ondas" viewBox="0 0 48 32"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>'

TRILHAS = [
 ("Engenharia de IA", "Cria assistentes, buscas e agentes com modelos prontos.", "Programa todo dia. Pouca matemática."),
 ("Automação com IA", "Liga planilha, e-mail e CRM a modelos de IA.", "Programa um pouco. Sem matemática."),
 ("Análise de dados", "Responde perguntas do negócio com dados.", "SQL e Python. Matemática básica."),
 ("Engenharia de dados", "Leva dados de vários sistemas a um lugar confiável.", "Programa todo dia. Pouca matemática."),
 ("Ciência de dados", "Cria modelos que preveem ou classificam.", "Programa todo dia. Bastante matemática."),
 ("IA na sua profissão", "Usa IA no trabalho que você já faz, com conferência.", "Não programa. Sem matemática."),
]
# título de cada etapa em uma ou duas faixas
FAIXAS = [("Base de", "programação"), ("Como os modelos", "funcionam"), ("Aplicações com", "API de modelo"), ("Busca em", "documentos"), ("Avaliação",), ("Agentes",), ("Produção",)]
DEPOIS = {"E": "", "I": "pode ficar para depois", "O": "opcional"}

# ---------- numeração: abertura da etapa, depois até 2 assuntos por página (3 quando a etapa tem 3) ----------
N = len(T.ETAPAS)
grupos = lambda a: [a] if len(a) == 3 else [a[k:k+2] for k in range(0, len(a), 2)]
pg_etapa, n = [], 5
for e in T.ETAPAS:
    pg_etapa.append(n); n += 1 + len(grupos(e["assuntos"]))
P_PAGOS, P_CERT, P_PLANO, P_FONTES = n, n + 1, n + 3, n + 4
TOTAL = sum(len(e["assuntos"]) for e in T.ETAPAS)
HORAS = sum(e["horas"] for e in T.ETAPAS)

paginas = []
def pag(corpo, id="", topo="", cls=""):
    n = len(paginas) + 1
    cab = f'<header><span>{topo}</span><a href="#mapa">Ver o mapa</a></header>' if topo else ""
    paginas.append(f'<section class="{cls}" id="{id or f"p{n}"}">{cab}{corpo}<footer>{n}</footer></section>')

F = lambda t, u: f'<a href="{u}">{t}</a>'
def faixas(ls): return "".join(f'<span class="tag {"clara" if k == 0 else "escura"}">{l}</span>' for k, l in enumerate(ls))

# ---------- abertura ----------
paginas.append(f'''<section class="capa grade" id="p1"><div class="marca">{LOGO}provavelmente</div>
<h1><span class="tag clara">O que estudar</span><span class="liga">pra trabalhar</span><span class="tag escura">com IA</span></h1>
<p class="sub">Engenharia de IA em {N} etapas: fontes grátis, o que vale pagar e os melhores certificados.</p>
<div class="homem">{CARA}<div class="terno"></div></div></section>''')

sit = [("Nunca programei", "Comece pela etapa 1, com calma. É a mais longa.", "e1", pg_etapa[0]), ("Já programo", "Pule para a etapa 2. Leva cerca de 12 horas.", "e2", pg_etapa[1]), ("Já uso IA dentro de um programa", "Confira a etapa 3 e veja o que falta.", "e3", pg_etapa[2]), ("Já tenho um sistema com IA", "Vá para a etapa 5 e meça se ele acerta.", "e5", pg_etapa[4]), ("Não quero programar", "Compare as seis trilhas antes de seguir.", "trilhas", 3)]
pag('<h1>Comece por aqui</h1><p class="lead">Toque na frase que mais parece com você.</p><div class="sit">' + "".join(f'<a href="#{h}"><span><b>{t}</b>{d}</span><i>{n}</i></a>' for t, d, h, n in sit) + '''</div><div class="fim"><h2>Como usar</h2><p>Faça um assunto por vez e marque quando conseguir fazer, não quando terminar o curso. Se o tempo for curto, pule os que dizem “pode ficar para depois”.</p></div>''', id="sumario")
pag('<h1>As seis trilhas</h1><p class="lead">Esta edição traz a primeira completa. Veja se ela combina com você.</p><div class="tri">' + "".join(f'<div class="{"on" if k == 0 else ""}"><b class="n">{k+1}</b><span><b>{a}</b>{b}<i>{c}</i></span></div>' for k, (a, b, c) in enumerate(TRILHAS)) + '</div>', id="trilhas")

pag(f'<h1>O mapa</h1><p class="lead">{TOTAL} assuntos e {N} projetos, cerca de {HORAS} horas.</p><div class="mapa">' + "".join(f'<div class="et"><a class="n" href="#e{i+1}">{i+1}</a><div><a class="nm" href="#e{i+1}">{e["nome"]}</a><div class="cx">' + "".join(f'<a class="{"" if a[1] == "E" else "dep"}" href="#e{i+1}a{j+1}">{a[0]}</a>' for j, a in enumerate(e["assuntos"])) + '</div></div></div>' for i, e in enumerate(T.ETAPAS)) + '</div><p class="leg"><i></i>Linha tracejada: pode ficar para depois.</p>', id="mapa", cls="pmapa")

# ---------- etapas ----------
def pago(x):
    if not x: return ''
    nome, link, idioma, preco, *_ = T.PAGOS[x[0]]
    if len(x) == 3: nome, link = f"{nome.split(',')[0]}: {x[1]}", x[2]
    nome = nome.replace(" horas", "&nbsp;horas")
    ing = ' <i>(inglês)</i>' if idioma == "EN" else ''
    return f'<p class="pago">Se quiser pagar: {F(nome, link)}{ing}, <b>{preco}</b></p>'
def assunto(i, j, a):
    nm, nv, texto, estudar, gratis, pg = a
    dep = f'<em>{DEPOIS[nv]}</em>' if DEPOIS[nv] else ''
    return f'<article id="e{i+1}a{j+1}"><h2>{nm}{dep}</h2><p>{texto}</p><div class="duas"><div><h3>O que estudar</h3><ul class="ck">{"".join(f"<li>{x}</li>" for x in estudar)}</ul></div><div><h3>Onde, de graça</h3><ul class="lk">{"".join(f"<li>{F(t, u)}" + (" <i>(inglês)</i>" if l == "en" else "") + "</li>" for l, t, u in gratis)}</ul></div></div>{pago(pg)}</article>'
for i, e in enumerate(T.ETAPAS):
    nome, desc, reqs = e["projeto"]
    assert len(paginas) + 1 == pg_etapa[i]
    pag(f'<div class="sobe"><span>Etapa {i+1} de {N}</span><span>{e["horas"]} horas</span></div><h1>{faixas(FAIXAS[i])}</h1><p class="lead">{e["objetivo"]}</p><figure>{DESENHOS[i]}</figure><div class="projeto" id="e{i+1}p"><h2>Projeto: {nome[0].lower() + nome[1:]}</h2><p>{desc}</p><ul class="ck">{"".join(f"<li>{r}</li>" for r in reqs)}</ul></div>', id=f"e{i+1}", cls="abre grade")
    j = 0
    for g in grupos(e["assuntos"]):
        pag("".join(assunto(i, j + k, a) for k, a in enumerate(g)), topo=f'Etapa {i+1}. {e["nome"]}', cls=f"assuntos t{len(g)}")
        j += len(g)

# ---------- pagos ----------
assert len(paginas) + 1 == P_PAGOS
item = lambda nome, link, preco, *ps: f'<div><div class="tp">{F(nome, link)}<b>{preco}</b></div><p>{" ".join(p for p in ps if p)}</p></div>'
L = T.PAGOS["livro"]
pag(f'<h1>O que vale pagar</h1><p class="lead">Dá para fazer tudo de graça. Pague uma coisa de cada vez.</p><div class="dest"><small>Se for comprar uma coisa só</small><div class="tp">{F(L[0], L[1])}<b>{L[3]}</b></div><p>{L[4]} Está em pré-venda, com lançamento em 15/1/2027. Leia a partir da etapa 2.</p></div><div class="pagos">' + "".join(item(p[0], p[1], p[3], p[5]) for p in (T.PAGOS[k] for k in ("python", "sql", "alura", "asimov", "dlai"))) + '</div>', topo="Cursos e livros", id="pagos")

# ---------- certificados ----------
C = T.CERT_VALE
prova = lambda c: f"Prova em {c[3].lower()}."
pag(f'<h1>Os melhores certificados</h1><p class="lead">Certificado ajuda a passar por um filtro, mas não substitui projeto. Faça um só, depois da etapa 4.</p><div class="dest"><small>A nossa primeira escolha</small><div class="tp">{F(C[0][0], C[0][1])}<b>{C[0][2]}</b></div><p>{C[0][4]} Prova em português e conteúdo próximo desta trilha.</p></div><div class="pagos">' + "".join(item(c[0], c[1], c[2], prova(c), c[4], c[5]) for c in C[1:]) + '</div>', topo="Certificados", id="cert")
pag('<h1>Para começar, e o que evitar</h1><h2>Para quem está começando</h2><div class="pagos">' + "".join(item(c[0], c[1], c[2], prova(c), c[4]) for c in T.CERT_INICIO) + '</div><h2>De graça</h2><div class="pagos">' + "".join(item(a, b, "R$ 0", c) for a, b, c in T.CERT_GRATIS) + '</div><h2>Espere ou evite</h2><div class="esp">' + "".join(f'<p><b>{F(a, c)}.</b> {b}</p>' for a, b, c in T.CERT_ESPERE) + '</div>', topo="Certificados")

# ---------- fechamento ----------
assert len(paginas) + 1 == P_PLANO
semanas = lambda h, desde: math.ceil(sum(e["horas"] for e in T.ETAPAS[desde:]) / h)
pag('<h1>Até o primeiro emprego</h1><table><tr><th>Seu ritmo</th><th>Do zero</th><th>Já programo</th></tr>' + "".join(f'<tr><td>{h} h por semana</td><td><b>{semanas(h,0)}</b> semanas</td><td><b>{semanas(h,1)}</b> semanas</td></tr>' for h in (5, 10, 15)) + '''</table><p>Candidate-se depois da etapa 4, com dois projetos publicados.</p>
<h2>O que esperar</h2><p>O cargo liderou a lista de empregos em alta do LinkedIn no Brasil em 2026. A Robert Half aponta de R$&nbsp;20.300 a R$&nbsp;28.200 por mês, mas quem chegou a ele tinha, em média, 3,6 anos de experiência. No primeiro emprego, conte com menos.</p>
<h2>No currículo</h2><p>Use o seu número real: “Criei um assistente que responde sobre um edital e cita a página. Acertou 41 de 50 perguntas”.</p><h2>Na entrevista</h2><div class="esp">''' + "".join(f'<p><b>{a}</b> {b}</p>' for a, b in T.ENTREVISTA) + '</div>', topo="Ritmo e entrevista", id="plano")
pag(f'''<h1>Fontes e método</h1><h2>Os números</h2>
<p>{F("Empregos em alta do LinkedIn, na Forbes", "https://forbes.com.br/carreira/2026/01/empregos-em-alta-para-2026-linkedin-lista-as-profissoes-que-mais-crescem-no-brasil/")}, para os 3,6 anos de experiência. {F("Guia Salarial 2027 da Robert Half", "https://www.roberthalf.com/br/pt/sobre-robert-half/imprensa/guiasalarial2027roberthalf")}, para o salário-base de novas contratações. Os dados da Anthropic têm link nos assuntos em que aparecem.</p>
<h2>Os preços</h2><p>Consultamos as páginas oficiais entre novembro e 28 de dezembro de 2026. Nenhum link daqui paga comissão. Os da Microsoft valem para o Brasil. O da {F("Alura", "https://www.alura.com.br/planos-cursos-online")} é o normal do plano anual: em 28 de dezembro havia 15% de desconto, 12x de R$ 103,70. Os livros têm o preço da Martins Fontes Paulista. Impostos e câmbio mudam os valores em dólar.</p>
<h2>O que é opinião nossa</h2><p>A ordem das etapas, as horas, os projetos e as recomendações. Não fizemos todos os cursos pagos: a escolha usa o conteúdo publicado, o preço e o idioma. Os desenhos que abrem as etapas são exemplos inventados.</p>
<h2>O que ficou de fora</h2><p>PyTorch, Kubernetes, React e modelos de imagem e áudio. São úteis, mas não no começo.</p>
<h2>Com o que comparamos</h2><p>{F("roadmap.sh", "https://roadmap.sh/ai-engineer")}, {F("Dataquest", "https://www.dataquest.io/blog/ai-engineer-roadmap/")}, {F("KDnuggets", "https://www.kdnuggets.com/how-to-become-an-ai-engineer-in-2026-a-self-study-roadmap")} e dois levantamentos de vagas, {F("um da Europa e dos EUA", "https://aishippingblog.com/p/what-1000-job-descriptions-reveal")} e {F("um de um site de entrevistas", "https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l")}. Nenhum mede só o Brasil.</p>
<h2>Encontrou um erro?</h2><p>Escreva para contato@provavelmente.com. Edição de dezembro de 2026.</p>''', topo="Fontes", id="fontes", cls="fontes")
assert len(paginas) == P_FONTES

CSS = '''@font-face{font-family:B;src:url(../docs/letra.woff2);font-weight:200 800}@font-face{font-family:L;src:url(leitura.woff2);font-weight:200 800}@page{size:148mm 236mm;margin:0}
*{box-sizing:border-box;margin:0}html{print-color-adjust:exact;-webkit-print-color-adjust:exact}a{color:inherit;text-decoration-thickness:.25mm;text-underline-offset:.7mm}ul{list-style:none;padding:0}
:root{--o:#E0793A;--p:#0F1418;--c:#FBFAF6;--s:#5b646b;--f:#EFEBE1}
section{width:148mm;height:236mm;position:relative;overflow:hidden;break-after:page;padding:13mm 13mm 17mm;font:430 13pt/1.45 L;color:var(--p);background:var(--c);display:flex;flex-direction:column}section:last-child{break-after:auto}
header{display:flex;justify-content:space-between;font:600 10.5pt/1 B;color:var(--s);margin:-3mm 0 9mm}footer{position:absolute;right:13mm;bottom:7.5mm;font:700 10.5pt/1 B}
h1,h2,h3,.tp,.n,.marca,.nm,.sobe,.sit b,.tri span>b,small,th{font-family:B}
h1{font-size:31pt;line-height:1;letter-spacing:-.04em;font-weight:800;margin-bottom:4.5mm;text-wrap:balance}h2{font-size:15pt;line-height:1.15;letter-spacing:-.025em;font-weight:800;margin:6mm 0 1.6mm}h3{font-size:10.5pt;line-height:1.2;font-weight:700;color:var(--s);margin-bottom:2mm}
.lead{font-size:15pt;line-height:1.36;margin-bottom:6mm;text-wrap:pretty}p{text-wrap:pretty}
.grade{background:linear-gradient(#ffffff24 .25mm,transparent .25mm) 0 0/9.25mm 9.25mm,linear-gradient(90deg,#ffffff24 .25mm,transparent .25mm) 0 0/9.25mm 9.25mm,var(--o)}
.tag{display:block;width:max-content;font-weight:800;letter-spacing:-.05em;line-height:1;padding:1.6mm 4mm 3mm;border-radius:1.8mm;position:relative}.clara{background:var(--c);rotate:-2.5deg;z-index:1}.escura{background:var(--p);color:var(--c);rotate:1.5deg;margin:1.2mm 0 0 5mm}
.marca{display:flex;align-items:center;gap:2.4mm;font-weight:800;font-size:16pt;letter-spacing:-.03em}.ondas{width:10mm;fill:none;stroke:var(--p);stroke-width:5;stroke-linecap:round}
.capa h1{font-size:50pt;margin:13mm 0 0}.liga{display:block;font-size:31pt;font-weight:700;padding:3.5mm 0 3mm 3mm}.sub{font-size:16pt;line-height:1.32;font-weight:550;max-width:112mm;margin-top:8mm}.homem{position:absolute;width:84mm;right:9mm;bottom:.2mm}.terno{height:72mm;background:url(terno.png) top/100% auto no-repeat}.homem .cara{display:block;width:47mm;margin:0 auto -6.5mm;position:relative;z-index:1;rotate:-7deg}
.sit{display:grid;gap:3mm}.sit a{display:grid;grid-template-columns:1fr auto;gap:4mm;align-items:center;text-decoration:none;background:var(--f);border-radius:3mm;padding:3.6mm 5mm 4.2mm;line-height:1.35}.sit b{display:block;font-size:16pt;line-height:1.2;letter-spacing:-.025em;margin-bottom:.4mm}.sit i,.n{font:800 14pt/1 B;color:var(--o)}.sit a:first-child{background:var(--o)}.sit a:first-child i{color:var(--p)}.fim{margin-top:auto}.fim h2{margin-top:0}
.tri{display:flex;flex-direction:column;flex:1;justify-content:space-between}.tri>div{display:grid;grid-template-columns:9mm 1fr;gap:3mm;padding:3mm 5mm 3.6mm;line-height:1.36;border-radius:3mm}.tri .on{background:var(--o)}.tri .n{font-size:20pt}.tri .on .n{color:var(--p)}.tri span>b{display:block;font-size:16pt;line-height:1.2;letter-spacing:-.025em}.tri i{display:block;font-style:normal;color:var(--s)}.tri .on i{color:var(--p)}
.pmapa .lead{margin-bottom:5mm;font-size:13.5pt}.pmapa h1{margin-bottom:2.5mm}.mapa{flex:1;display:flex;flex-direction:column;justify-content:space-between;position:relative}.mapa:before{content:"";position:absolute;left:4.5mm;top:4mm;bottom:20mm;border-left:.7mm solid var(--p)}.et{display:grid;grid-template-columns:9.7mm 1fr;gap:4mm;position:relative}.et .n{width:9.7mm;height:9.7mm;border-radius:50%;background:var(--o);color:var(--p);display:grid;place-items:center;font-size:13pt;text-decoration:none;box-shadow:0 0 0 1.4mm var(--c)}.nm{display:block;font-weight:800;font-size:14.5pt;line-height:1;letter-spacing:-.025em;text-decoration:none;padding:1.6mm 0 1.9mm}.cx{display:grid;grid-template-columns:1fr 1fr;gap:1.2mm}.cx a{font:600 10pt/1.1 B;letter-spacing:-.01em;text-decoration:none;background:var(--f);border:.35mm solid var(--f);border-radius:1.4mm;padding:1.15mm 2.2mm 1.5mm;white-space:nowrap}.cx .dep{background:none;border:.35mm dashed #8b9298}.leg{font-size:10.5pt;line-height:1;color:var(--s);margin-top:4mm;display:flex;gap:2.5mm;align-items:center}.leg i{width:8mm;border-top:.4mm dashed #5b646b}
.abre{padding-top:11mm}.sobe{display:flex;justify-content:space-between;font-weight:700;font-size:12.5pt;line-height:1;margin-bottom:8mm}.abre h1{font-size:36pt;margin:0 0 7mm}.abre .lead{margin-bottom:0;font-size:14pt;font-weight:500}figure{flex:1;min-height:0;display:grid;align-items:center;margin:5mm 0}figure svg{display:block;width:100%;background:var(--p);border-radius:3mm}
.projeto{background:var(--c);border-radius:3mm;padding:5mm 6mm 5.6mm;line-height:1.4}.projeto h2{margin:0 0 1.4mm;font-size:17pt}.projeto .ck{margin-top:2.6mm}
.ck{display:grid;gap:1.7mm}.ck li{position:relative;padding-left:6mm;line-height:1.3}.ck li:before{content:"";position:absolute;left:0;top:.8mm;width:3.2mm;height:3.2mm;border:.4mm solid var(--p);border-radius:.8mm}.lk{display:grid;gap:1.7mm}.lk li{line-height:1.3}.lk a{font-weight:600}.lk i,.pago i{font-style:normal;color:var(--s);font-weight:430;white-space:nowrap}
.assuntos{--g:13.4pt}article{flex:1 0 auto;padding-bottom:5mm;font-size:var(--g);line-height:1.44}article+article{border-top:.5mm solid var(--p);padding-top:7mm}article h2{font-size:24pt;line-height:1.04;letter-spacing:-.035em;margin:0 0 3mm}article em{display:block;font:600 11pt/1 B;letter-spacing:0;color:#A84610;margin-top:1.8mm}.duas{display:grid;grid-template-columns:57mm 1fr;gap:5mm;margin-top:5mm;font-size:12.2pt}.pago{margin-top:4.5mm;font-size:12.2pt;color:#3a4248}.pago b{font-weight:750;white-space:nowrap}
.t3{--g:12pt}.t3 article h2{font-size:19pt;margin-bottom:2mm}.t3 article{line-height:1.38}.t3 article{padding-bottom:3.5mm}.t3 article+article{padding-top:4.5mm}.t3 .duas{margin-top:3.2mm;font-size:11.6pt}.t3 .ck,.t3 .lk{gap:1.1mm}.t3 .pago{margin-top:3mm;font-size:11.6pt}.t3 h3{margin-bottom:1.4mm}.t3 header{margin-bottom:7mm}
.tp{display:grid;grid-template-columns:1fr auto;gap:5mm;font-size:15pt;line-height:1.2;letter-spacing:-.02em;font-weight:800;margin-bottom:1mm}.dest{background:var(--o);border-radius:3mm;padding:4mm 5.5mm 4.6mm;margin-bottom:5mm}.dest .tp{font-size:19pt;line-height:1.1;margin:1.4mm 0 1.8mm}.dest small{font-size:11pt;font-weight:700}
.pagos{display:grid;gap:4mm}.pagos p{line-height:1.4}.pagos .tp b{color:#A84610}h2+.pagos{gap:2.2mm}h2+.pagos .tp{font-size:13.5pt;margin-bottom:.4mm}h2+.pagos p,.esp p{font-size:12.2pt;line-height:1.36}.esp p+p{margin-top:1.6mm}
table{border-collapse:collapse;width:100%;margin-bottom:4mm}th{text-align:left;font-size:10.5pt;font-weight:700;color:var(--s);padding-bottom:2mm}td{border-top:.25mm solid #0f141833;padding:2.4mm 0 2.8mm}td b{font:800 17pt/1 B}
.fontes{font-size:11.8pt;line-height:1.4}.fontes h1{margin-bottom:1mm}.fontes h2{font-size:13.2pt;margin:4mm 0 1mm}
b,strong{font-weight:750}'''
html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>O que estudar para trabalhar com IA</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>'
(AQUI / "trilhas.html").write_text(html, encoding="utf-8")
subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", (AQUI / "trilhas.html").as_uri()], check=True, capture_output=True)
print(len(paginas), "páginas,", TOTAL, "assuntos,", HORAS, "horas,", PDF.stat().st_size // 1024, "KB")
