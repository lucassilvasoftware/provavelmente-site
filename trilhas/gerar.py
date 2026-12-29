"""Gera docs/trilhas-de-carreira-em-ia.pdf. Precisa do Google Chrome.

O conteúdo da trilha fica em engenharia_ia.py. Os desenhos que abrem cada etapa ficam em desenhos.py.
A explicação e o exemplo de cada assunto ficam em explica.py.
Regra do visual: página de livro técnico. Texto em serifa, uma cor por nível, exemplo sempre com legenda.
"""
import html as H_, math, subprocess
from pathlib import Path
import engenharia_ia as T
from desenhos import desenhos
from explica import X, ETAPA, TRILHAS

AQUI = Path(__file__).parent
PDF = AQUI.parent / "docs" / "trilhas-de-carreira-em-ia.pdf"
ONDA = '<svg class="onda" viewBox="0 0 48 32"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>'

# (nível, frase de quem está nele, etapas)
NIVEIS = [("Iniciante", "Nunca programei, ou só segui tutorial.", (0,)),
 ("Intermediário", "Já programo, mas ainda não coloquei IA num sistema.", (1, 2, 3)),
 ("Avançado", "Tenho um sistema com IA e não sei medir se ele acerta.", (4, 5)),
 ("Profissional", "Já meço a qualidade e quero abrir para outras pessoas.", (6,))]
COR = ["#F0B33C", "#E0793A", "#B0412F", "#4A2338"]
CLARO = ["#FCEFD2", "#F9E1D2", "#F0D6D0", "#DDD3D8"]
TXT = ["#0F1418", "#0F1418", "#fff", "#fff"]
DEPOIS = {"E": "", "I": "pode ficar para depois", "O": "opcional"}

# ---------- numeração: abertura da etapa e uma página por assunto ----------
E, N = T.ETAPAS, len(T.ETAPAS)
nivel = [next(k for k, x in enumerate(NIVEIS) if i in x[2]) for i in range(N)]
P_TRILHAS, P_MAPA = 3, 6
pg_etapa, n = [], P_MAPA + 1
for e in E:
    pg_etapa.append(n); n += 1 + len(e["assuntos"])
P_PAGOS, P_CERT, P_PLANO, P_FONTES = n, n + 1, n + 3, n + 4
TOTAL = sum(len(e["assuntos"]) for e in E)
H = [e["horas"] for e in E]
HORAS = sum(H)

paginas = []
def pag(corpo, id="", esq="", dir='<a href="#mapa">Ver o mapa</a>', cls="", pe="", aba=None):
    n = len(paginas) + 1
    paginas.append(f'<section class="{cls}" id="{id or f"p{n}"}"><div class="l"><span>{esq}</span><span>{dir}</span></div>{corpo}<div class="pe"><span>{pe}</span><span>{n}</span></div>{"" if aba is None else f'<div class="aba" style="background:{COR[nivel[aba]]};color:{TXT[nivel[aba]]};top:{24+aba*27}mm">{aba+1}</div>'}</section>')
F = lambda t, u: f'<a href="{u}">{t}</a>'
linha = lambda rot, corpo: f'<div class="fx"><b>{rot}</b><div>{corpo}</div></div>'
item = lambda nome, link, preco, *ps: linha(preco, f'<h3>{F(nome, link)}</h3><p>{" ".join(p for p in ps if p)}</p>')
ck = lambda xs: '<ul class="ck">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"

# ---------- os personagens ----------
# Dois personagens. PERFIL é o Lucas, o personagem do canal: assina a capa.
# cara(k) é quem está aprendendo, a audiência: aparece nos níveis, do perdido ao confiante.
PERFIL = '<circle r="46" fill="#FBFAF6" stroke="#0F1418" stroke-width="5.4"/><g transform="translate(0 2.4) scale(1.31)" fill="none" stroke="#0F1418" stroke-width="4.6" stroke-linecap="round"><ellipse cx="-14" cy="-4" rx="5.4" ry="6.6" fill="#0F1418" stroke="none"/><ellipse cx="14" cy="-4" rx="5.4" ry="6.6" fill="#0F1418" stroke="none"/><path d="M-22 -18Q-14 -24 -6 -18M6 -18Q14 -24 22 -18"/><path d="M-14 15.5C-5 18.5 9 18.5 16 9" stroke-width="5"/></g>'
# No nível profissional ela usa óculos de grau (pedido do Lucas).
OCULOS = '<g fill="none" stroke="#0F1418" stroke-linecap="round"><g stroke-width="5"><rect x="-37" y="-27" width="33" height="30" rx="9" fill="#fff"/><rect x="5" y="-27" width="33" height="30" rx="9" fill="#fff"/><path d="M-4 -15Q.5 -19 5 -15M-37 -17L-42 -18M38 -17L42 -18"/></g><circle cx="-20" cy="-11.5" r="10.5" stroke-width="2.4"/><circle cx="21" cy="-12.5" r="8" stroke-width="2.4"/></g>'
def cara(k=0):
    (ax, ay), (bx, by), boca = [((-24, -4), (24, -15), "M-20 24Q-8 14 2 23T24 19"), ((-12, -17), (23, -18), "M-20 23Q-6 18 4 22T24 20"), ((-15, -8), (21, -10), "M-20 20Q2 30 24 17"), ((-18, -11), (22, -12), "M-23 15Q2 42 27 13")][k]
    olhos = OCULOS if k == 3 else '<circle cx="-17" cy="-10" r="17" fill="#fff" stroke="#0F1418" stroke-width="3.6"/><circle cx="19" cy="-12" r="12" fill="#fff" stroke="#0F1418" stroke-width="3.6"/>'
    return f'<svg class="cara" viewBox="-50 -50 100 100"><circle r="47" fill="#FBFAF6" stroke="#0F1418" stroke-width="4"/>{olhos}<circle r="6" cx="{ax}" cy="{ay}" fill="#0F1418"/><circle r="5.5" cx="{bx}" cy="{by}" fill="#0F1418"/><path d="{boca}" fill="none" stroke="#0F1418" stroke-width="4.6" stroke-linecap="round"/></svg>'

# ---------- capa ----------
paginas.append(f'''<section class="capa" id="p1"><div class="marca">{ONDA}provavelmente</div>
<h1><span class="tag clara">Engenharia de IA</span><span class="liga">do zero ao</span><span class="tag escura">primeiro projeto</span></h1>
<p class="sub">Guia grátis em {N} etapas: o que estudar, onde aprender de graça e quais certificados fazer.</p>
<div class="homem"><svg class="cara" viewBox="-50 -50 100 100">{PERFIL}</svg><div class="terno"></div></div></section>''')

# ---------- níveis ----------
m = '<div class="h"></div>' + "".join(f'<div class="h">{i+1}</div>' for i in range(N))
for k, (nm, frase, ets) in enumerate(NIVEIS):
    et = "Etapa 1" if ets == (0,) else f"Etapa {ets[0]+1}" if len(ets) == 1 else f"Etapas {ets[0]+1} a {ets[-1]+1}" if len(ets) > 2 else f"Etapas {ets[0]+1} e {ets[1]+1}"
    m += f'<a class="n" href="#e{ets[0]+1}">{cara(k)}<span><h2>{nm}</h2><p>“{frase}”</p><small>{et}, página {pg_etapa[ets[0]]}</small></span></a>'
    m += "".join(f'<div class="q"><u style="background:{"none" if nivel[i] < k else COR[k] if nivel[i] == k else CLARO[k]};{"border:.25mm solid #c9c4b8" if nivel[i] < k else ""}">{"<svg viewBox=\'0 0 10 10\'><path d=\'M1.5 5.4L4 8L8.6 2.4\'/></svg>" if nivel[i] < k else ""}</u></div>' for i in range(N))
pag(f'<h1>Ache o seu nível</h1><p class="lead">Leia as quatro frases e fique com a que mais parece com você. A linha dela mostra em qual das sete etapas começar.</p><div class="mt">{m}</div><p class="chave"><i style="background:{COR[1]}"></i>comece aqui <i style="background:{CLARO[1]}"></i>vem depois <i class="ok"></i>você já sabe</p>', id="sumario", esq="Antes de começar")

# ---------- trilhas ----------
med = lambda v: '<span class="med">' + "".join(f'<i class="{"c" if k < v else ""}"></i>' for k in range(10)) + "</span>"
pag('<h1>As seis trilhas</h1><p class="lead">“Trabalhar com IA” pode ser seis trabalhos bem diferentes. Antes de estudar, veja quanto cada um pede de programação e de matemática. As notas vão de 0 a 10 e são a nossa estimativa.</p><div class="tri"><div class="cb"><span></span><span>Programação</span><span>Matemática</span></div>' + "".join(f'<a href="#t{k+1}"><span><h2>{t[0]}</h2><p>{t[1]}</p></span>{med(t[2])}{med(t[3])}</a>' for k, t in enumerate(TRILHAS)) + '</div><p class="nota">Esta edição traz a primeira trilha completa. Se você não quer programar, leia primeiro sobre a 2 e a 6.</p>', id="trilhas", esq="Antes de começar")
for p in (0, 3):
    pag("".join(f'<article class="tr" id="t{p+k+1}"><h2><span>{p+k+1}</span>{t[0]}</h2><p>{t[4]}</p><dl><dt>No dia a dia</dt><dd>{t[5]}</dd><dt>Comece por</dt><dd>{t[6]}</dd><dt>É para quem</dt><dd>{t[7][0].lower() + t[7][1:]}</dd></dl></article>' for k, t in enumerate(TRILHAS[p:p+3])), esq="As seis trilhas", cls="trs")
assert len(paginas) + 1 == P_MAPA

# ---------- mapa ----------
pag('<h1>O mapa da trilha</h1><div class="mapa">' + "".join(f'<div class="et"><a class="n" style="background:{COR[nivel[i]]};color:{TXT[nivel[i]]}" href="#e{i+1}">{i+1}</a><div><h2><a href="#e{i+1}">{e["nome"]}</a></h2><div class="cx">' + "".join(f'<a class="{"" if a[1] == "E" else "dep"}" href="#e{i+1}a{j+1}">{a[0]}</a>' for j, a in enumerate(e["assuntos"])) + '</div></div></div>' for i, e in enumerate(E)) + '</div>', id="mapa", esq="Antes de começar", dir="Toque num assunto para abrir", cls="pmapa", pe="Tracejado: pode ficar para depois.")

# ---------- etapas ----------
def fonte(x):
    if not x: return ''
    nome, link, idioma, preco, *_ = T.PAGOS[x[0]]
    if len(x) == 3: nome, link = f"{nome.split(',')[0]}: {x[1]}", x[2]
    return f'<tr><td>{F(nome, link)}</td><td>{"inglês" if idioma == "EN" else "português"}</td><td>{preco}</td></tr>'
def exemplo(ex):
    if isinstance(ex, str): return f'<pre>{H_.escape(ex.strip(), quote=False)}</pre>'
    return '<table class="ex"><tr>' + "".join(f"<th>{c}</th>" for c in ex[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in ex[1:]) + "</table>"
nf = 0
for i, e in enumerate(E):
    nome, desc, reqs = e["projeto"]
    k, titulo = nivel[i], e["nome"].replace(" (RAG)", "")
    porque, leg = ETAPA[i]
    assert len(paginas) + 1 == pg_etapa[i]
    pag(f'<div class="ab"><h1><span style="color:{COR[k]}">{i+1}</span>{titulo}</h1><p class="o">{e["objetivo"]}</p><p>{porque}</p></div><figure><div style="background:{CLARO[k]}">{desenhos(CLARO[k], "#0F1418", COR[k], TXT[k])[i]}</div><figcaption><b>Figura {i+1}.</b> {leg}</figcaption></figure><div class="pj" id="e{i+1}p"><h2>Projeto: {nome[0].lower() + nome[1:]}</h2><p>{desc}</p><h3>Está pronto quando</h3>{ck(reqs)}</div>', id=f"e{i+1}", esq=f"Etapa {i+1} de {N}, nível {NIVEIS[k][0].lower()}, {e['horas']} horas", aba=i)
    for j, (nm, nv, texto, estudar, gratis, pg) in enumerate(e["assuntos"]):
        mais, ex, leg, exp, quando = X[nm]
        assert len(exp) == len(estudar), nm
        est = "".join(f"<li><b>{a}:</b> {b}</li>" for a, b in zip(estudar, exp))
        fts = "".join(f'<tr><td>{F(t, u)}</td><td>{"inglês" if l == "en" else "português"}</td><td>grátis</td></tr>' for l, t, u in gratis) + fonte(pg)
        pag(f'<article class="as" id="e{i+1}a{j+1}"><h1><span style="color:{COR[k] if k else "#B97F10"}">{i+1}.{j+1}</span>{nm}</h1>{f"<em>{DEPOIS[nv][0].upper() + DEPOIS[nv][1:]}</em>" if DEPOIS[nv] else ""}<p>{texto}</p><p>{mais}</p><figure>{exemplo(ex)}<figcaption><b>Exemplo {i+1}.{j+1}.</b> {leg}</figcaption></figure><h2>O que estudar</h2><ul class="ck">{est}</ul><h2>Onde estudar</h2><table class="ft">{fts}</table><p class="qd" style="border-color:{COR[k]}"><b>Siga em frente quando</b> {quando}</p></article>', esq=f"{i+1}. {titulo}", aba=i)

# ---------- pagos ----------
assert len(paginas) + 1 == P_PAGOS
L = T.PAGOS["livro"]
pag(f'<h1>O que vale pagar</h1><p class="lead">Dá para fazer tudo de graça. Pague uma coisa de cada vez.</p><div class="dest"><b>{L[3]}</b><div><h2>{F(L[0], L[1])}</h2><p>Se for comprar uma coisa só, é esta. {L[4]} Está em pré-venda, com lançamento em 15/1/2027. Leia a partir da etapa 2.</p></div></div>' + "".join(item(p[0], p[1], p[3], p[4], p[5]) for p in (T.PAGOS[k] for k in ("python", "sql", "alura", "asimov", "dlai"))), esq="Cursos e livros", id="pagos", cls="tab pg")

# ---------- certificados ----------
C = T.CERT_VALE
prova = lambda c: f"Prova em {c[3].lower()}."
pag(f'<h1>Os melhores certificados</h1><p class="lead">Certificado ajuda a passar por um filtro, mas não substitui projeto. Faça um só, depois da etapa 4.</p><div class="dest"><b>{C[0][2]}</b><div><h2>{F(C[0][0], C[0][1])}</h2><p>É a nossa primeira escolha. {C[0][4]} Prova em português e conteúdo próximo desta trilha.</p></div></div>' + "".join(item(c[0], c[1], c[2], prova(c), c[4], c[5]) for c in C[1:]), esq="Certificados", id="cert", cls="tab")
pag('<h1>Para começar, e o que evitar</h1><h2>Para quem está começando</h2>' + "".join(item(c[0], c[1], c[2], prova(c), c[4]) for c in T.CERT_INICIO) + "".join(item(a, b, "R$ 0", c) for a, b, c in T.CERT_GRATIS) + '<h2>Espere ou evite</h2>' + "".join(item(a, c, "Não agora" if k else "Não compre", b) for k, (a, b, c) in enumerate(T.CERT_ESPERE)), esq="Certificados", cls="tab c2")

# ---------- fechamento ----------
assert len(paginas) + 1 == P_PLANO
semanas = lambda h, desde: math.ceil(sum(H[desde:]) / h)
def barra(h, desde, cor): return f'<div class="br"><u style="width:{semanas(h, desde)/42*72}%;background:{cor}"></u><b>{semanas(h, desde)} semanas</b></div>'
pag('<h1>Até o primeiro emprego</h1><p class="leg"><i style="background:%s"></i>Do zero <i style="background:%s"></i>Já programo</p>' % (COR[0], COR[1]) + "".join(linha(f"{h} h por semana", barra(h, 0, COR[0]) + barra(h, 1, COR[1])) for h in (5, 10, 15)) + linha("Quando tentar", "<p>Depois da etapa 4, com dois projetos publicados.</p>") + linha("Salário", "<p>A Robert Half aponta de R$&nbsp;20.300 a R$&nbsp;28.200 por mês. Quem chegou ao cargo tinha, em média, 3,6 anos de experiência. No primeiro emprego, conte com menos.</p>") + linha("Currículo", "<p>Use o seu número real: “Criei um assistente que responde sobre um edital e cita a página. Acertou 41 de 50 perguntas”.</p>") + linha("Entrevista", "".join(f'<p><strong>{a}</strong> {b}</p>' for a, b in T.ENTREVISTA)), esq="Ritmo e entrevista", id="plano", cls="tab")
pag('<h1>Fontes e método</h1>' + "".join(linha(a, f"<p>{b}</p>") for a, b in [
 ("Números", f'{F("Empregos em alta do LinkedIn, na Forbes", "https://forbes.com.br/carreira/2026/01/empregos-em-alta-para-2026-linkedin-lista-as-profissoes-que-mais-crescem-no-brasil/")}, para a experiência média. {F("Guia Salarial 2027 da Robert Half", "https://www.roberthalf.com/br/pt/sobre-robert-half/imprensa/guiasalarial2027roberthalf")}, para o salário-base de novas contratações. Os dados da Anthropic têm link nos assuntos em que aparecem.'),
 ("Preços", f'Consultamos as páginas oficiais entre novembro e 28 de dezembro de 2026. Os da Microsoft valem para o Brasil. O da {F("Alura", "https://www.alura.com.br/planos-cursos-online")} é o normal do plano anual: em 28 de dezembro havia 15% de desconto, 12x de R$ 103,70. Os livros têm o preço da Martins Fontes Paulista. Impostos e câmbio mudam os valores em dólar. Nenhum link paga comissão.'),
 ("Opinião nossa", "A ordem das etapas, os níveis, as horas, os projetos e as recomendações. Não fizemos todos os cursos pagos: a escolha usa o conteúdo publicado, o preço e o idioma. Os desenhos das etapas são exemplos inventados."),
 ("Ficou de fora", "PyTorch, Kubernetes, React e modelos de imagem e áudio. São úteis, mas não no começo."),
 ("Comparamos com", f'{F("roadmap.sh", "https://roadmap.sh/ai-engineer")}, {F("Dataquest", "https://www.dataquest.io/blog/ai-engineer-roadmap/")}, {F("KDnuggets", "https://www.kdnuggets.com/how-to-become-an-ai-engineer-in-2026-a-self-study-roadmap")} e dois levantamentos de vagas, {F("um da Europa e dos EUA", "https://aishippingblog.com/p/what-1000-job-descriptions-reveal")} e {F("um de um site de entrevistas", "https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l")}. Nenhum mede só o Brasil.'),
 ("Achou um erro?", "Escreva para contato@provavelmente.com."),
]), esq="Fontes", id="fontes", cls="tab")
assert len(paginas) == P_FONTES

letra = lambda fam, arq, w: f"@font-face{{font-family:{fam};src:url(fontes/{arq}-latin-{w}-normal.woff2);font-weight:{w}}}"
CSS = "".join(letra("S", "ibm-plex-sans-condensed", w) for w in (400, 500, 600, 700)) + letra("M", "ibm-plex-mono", 500) + letra("R", "ibm-plex-serif", 400) + letra("R", "ibm-plex-serif", 600) + '''@font-face{font-family:B;src:url(../docs/letra.woff2);font-weight:200 800}@font-face{font-family:L;src:url(leitura.woff2);font-weight:200 800}@page{size:148mm 236mm;margin:0}
*{box-sizing:border-box;margin:0}html{print-color-adjust:exact;-webkit-print-color-adjust:exact}a{color:inherit;text-decoration-thickness:.2mm;text-underline-offset:.8mm}ul{list-style:none;padding:0}i{font-style:normal}table{border-collapse:collapse;width:100%}
:root{--p:#0F1418;--m:#5d6469;--f:.2mm solid #b9b4a8;--g:.35mm solid #0F1418}
section{width:148mm;height:236mm;position:relative;overflow:hidden;break-after:page;padding:9mm 13mm 14mm;background:#FBFAF6;color:var(--p);font:400 11.7pt/1.45 R;display:flex;flex-direction:column}section:last-child{break-after:auto}p{text-wrap:pretty}
.l,.pe{font:400 9.6pt/1 S;color:var(--m);display:flex;justify-content:space-between}.l{border-bottom:var(--f);padding-bottom:2.2mm;margin-bottom:6.5mm}.pe{position:absolute;left:13mm;right:13mm;bottom:6.5mm}.pe span:last-child{font:600 10.5pt/1 S;color:var(--p)}
.aba{position:absolute;right:0;width:6mm;height:13mm;font:600 11pt/13mm S;text-align:center}
h1,h2,h3{font-family:S;font-weight:600;letter-spacing:-.012em;line-height:1.12}h1{font-size:27pt;margin-bottom:4.5mm}h2{font-size:14pt}h3{font-size:11.6pt}.lead{margin-bottom:7mm}
.capa{padding:13mm 13mm 0;background:linear-gradient(#ffffff24 .25mm,transparent .25mm) 0 0/9.25mm 9.25mm,linear-gradient(90deg,#ffffff24 .25mm,transparent .25mm) 0 0/9.25mm 9.25mm,#E0793A;font-family:B}.capa .tag{display:block;width:max-content;font-weight:800;letter-spacing:-.05em;line-height:1;padding:1.6mm 4mm 3mm;border-radius:1.8mm;position:relative}.clara{background:#FBFAF6;rotate:-2.5deg;z-index:1}.escura{background:var(--p);color:#FBFAF6;rotate:1.5deg;margin:1.2mm 0 0 5mm}.marca{display:flex;align-items:center;gap:2.4mm;font-weight:800;font-size:16pt;letter-spacing:-.03em}.onda{width:10mm;fill:none;stroke:var(--p);stroke-width:5;stroke-linecap:round}.capa h1{font-family:B;font-size:43pt;margin:13mm 0 0;letter-spacing:-.04em;line-height:1}.liga{display:block;font-size:31pt;font-weight:700;padding:3.5mm 0 3mm 3mm}.sub{font:550 16pt/1.32 L;max-width:112mm;margin-top:8mm}.homem{position:absolute;width:84mm;right:9mm;bottom:.2mm}.terno{height:72mm;background:url(terno.png) top/100% auto no-repeat}.homem .cara{display:block;width:47mm;margin:0 auto -6.5mm;position:relative;z-index:1;rotate:-4deg}
.mt{display:grid;grid-template-columns:1fr repeat(7,6mm);column-gap:.7mm;grid-template-rows:auto repeat(4,1fr);flex:1}.mt .h{font:500 10pt/1 S;color:var(--m);text-align:center;padding-bottom:2mm}.mt .n{display:grid;grid-template-columns:18mm 1fr;gap:4.5mm;align-items:center;border-top:var(--f);text-decoration:none;padding-right:4mm}.mt .q{border-top:var(--f);padding:3mm 0}.mt u{display:grid;place-items:center;height:100%;text-decoration:none}.mt u svg{width:3.6mm;fill:none;stroke:#8d897e;stroke-width:1.3}.mt h2{font-size:17pt}.mt p{font-size:11.2pt;line-height:1.36;margin:.8mm 0 1.4mm}.mt small{font:500 10.4pt/1.2 S}
.chave{font:400 10.6pt/1 S;border-top:var(--f);padding-top:4mm}.chave i{display:inline-block;width:3.6mm;height:3.6mm;margin:0 1.4mm 0 5mm;vertical-align:-.6mm}.chave i:first-child{margin-left:0}.ok{border:.25mm solid #a9a497}
.tri{display:grid;flex:1;margin-bottom:5mm}.tri>*{display:grid;grid-template-columns:1fr 32mm 32mm;gap:5mm;align-items:center;border-top:var(--f);text-decoration:none}.tri .cb{border:0;font:500 10.4pt/1 S;color:var(--m);padding-bottom:2mm;align-self:end}.tri h2{font-size:14.6pt}.tri p{font:400 11.4pt/1.3 S;color:var(--m)}.med{display:grid;grid-template-columns:repeat(10,1fr);gap:.5mm}.med i{height:5mm;background:#e6e1d5}.med .c{background:#E0793A}.med+.med .c{background:#4A2338}.nota{border-top:var(--f);padding-top:4mm}
.trs{justify-content:space-between}.trs .l{margin-bottom:0}.trs{padding-bottom:15mm}.trs dl{font-size:11.2pt;line-height:1.3}.trs article{line-height:1.4}.trs dt,.trs dd{padding:1mm 0}.trs article:first-of-type{margin-top:5mm}.tr h2{font-size:18pt;margin-bottom:2mm}.tr h2 span{color:#E0793A;margin-right:3mm}dl{display:grid;grid-template-columns:25mm 1fr;margin-top:2.6mm;font:400 11.6pt/1.36 S}dt,dd{margin:0;border-top:var(--f);padding:1.3mm 0}dt{font-weight:600}
.pmapa h1{margin-bottom:4mm}.pmapa .l{margin-bottom:6mm}.mapa{flex:1;display:flex;flex-direction:column;justify-content:space-between;margin-bottom:4mm}.et{display:grid;grid-template-columns:10mm 1fr;gap:4mm}.et .n{font:600 14pt/1 S;display:grid;place-items:center;text-decoration:none}.et h2{font-size:13.6pt;margin-bottom:1.4mm}.cx{display:grid;grid-template-columns:1fr 1fr;gap:1.1mm}.cx a{font:500 11.2pt/1.1 S;text-decoration:none;background:#efebe1;border:.25mm solid #efebe1;padding:1mm 2mm 1.2mm}.cx .dep{background:none;border:.25mm dashed #8d897e}
.ab h1{font-size:32pt;line-height:1.02;margin-bottom:4mm;display:grid;grid-template-columns:auto 1fr;gap:5mm;align-items:center;text-wrap:balance}.ab h1 span{font-size:66pt;line-height:.86}.ab p+p{margin-top:2.4mm}.o{font-weight:600}
figure{margin:0}figure>div{padding:5mm 6mm}figure svg{display:block;width:100%}figcaption{font:400 10.4pt/1.35 S;color:var(--m);margin-top:2mm}figcaption b{color:var(--p)}
.ab+figure{margin:auto 0}.ab+figure>div{padding:5mm 12mm}.pj{border-top:var(--g);padding-top:3.4mm}.pj h2{margin-bottom:1.4mm}.pj h3{margin:2.6mm 0 1.4mm}
.ck{font:400 11.4pt/1.33 S}.ck li{padding-left:5.4mm;position:relative;margin-bottom:.8mm}.ck li:before{content:"";position:absolute;left:0;top:1.1mm;width:2.8mm;height:2.8mm;border:.25mm solid var(--p)}
.as{flex:1;display:flex;flex-direction:column}.as h1{font-size:24pt;margin-bottom:3.6mm;display:flex;gap:4mm}.as h1 span{font-weight:500}.as em{font:500 10.6pt/1 S;color:var(--m);margin:-1.6mm 0 3.4mm}.as p+p{margin-top:2mm}.as figure{margin:auto 0;padding:3mm 0}.as h2{font-size:12.4pt;margin-bottom:1.4mm}.as .ck+h2{margin-top:1.6mm}.as .ck{margin-bottom:auto}
pre{font:500 9.2pt/1.42 M;background:#f1ede3;padding:2.6mm 4mm;white-space:pre}.ex{font:400 11.2pt/1.32 S;border-top:var(--g);border-bottom:var(--g)}.ex th{text-align:left;font-weight:600;padding:1.4mm 3mm 1.4mm 0;border-bottom:var(--f);vertical-align:bottom}.ex td{padding:1.4mm 3mm 1.4mm 0;vertical-align:top}.ex tr+tr+tr td{border-top:var(--f)}
.ft{font:400 11.4pt/1.3 S;margin-bottom:auto}.ft td{border-top:var(--f);padding:1mm 3mm 1mm 0;vertical-align:top}.ft td:first-child{font-weight:500}.ft td+td{color:var(--m);width:18mm}.ft td:last-child{width:25mm;white-space:nowrap;text-align:right;padding-right:0}
.as .qd{border-left:1.2mm solid;padding:.4mm 0 .4mm 4mm;margin-top:3mm}
.tab{font:400 11.8pt/1.38 S}.tab .lead{font:400 11.8pt/1.48 R;margin-bottom:5mm}.fx{display:grid;grid-template-columns:27mm 1fr;gap:4mm;border-top:var(--f);padding:2mm 0}.fx>b{font-weight:500;color:var(--m)}.fx h3{font-size:12.6pt}.fx h3 a,.dest h2 a{text-decoration:underline;text-decoration-thickness:.2mm}.tab p+p{margin-top:.8mm}
.dest{display:grid;grid-template-columns:27mm 1fr;gap:4mm;border-top:var(--g);border-bottom:var(--g);background:#F9E1D2;margin-bottom:3mm;padding:3.4mm 0 3.8mm}.dest>b{padding-left:3mm;font-weight:600}.dest>div{padding-right:4mm}.dest h2{margin-bottom:1mm}.dest+.fx{border:0}
.c2 h2{margin:4mm 0 2mm}.c2 h1+h2{margin-top:0}.c2 .fx{padding:1.5mm 0}
.leg{font-weight:500;margin-bottom:3mm}.leg i{display:inline-block;width:3.4mm;height:3.4mm;margin:0 1.6mm 0 0;vertical-align:-.4mm}.leg i+i{margin-left:5mm}.br{display:flex;align-items:center;gap:2mm}.br u{height:4.4mm;flex:none}.br+.br{margin-top:1mm}.br b{font-weight:500;white-space:nowrap;line-height:1}
b,strong{font-weight:600}'''
html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Guia de Engenharia de IA: do zero ao primeiro projeto</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>'
(AQUI / "trilhas.html").write_text(html, encoding="utf-8")
subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", (AQUI / "trilhas.html").as_uri()], check=True, capture_output=True)
print(len(paginas), "páginas,", TOTAL, "assuntos,", HORAS, "horas,", PDF.stat().st_size // 1024, "KB")
