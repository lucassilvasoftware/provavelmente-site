"""Gera docs/trilhas-de-carreira-em-ia.pdf. Precisa do Google Chrome.

O conteúdo da trilha fica em engenharia_ia.py. Os desenhos que abrem cada etapa ficam em desenhos.py.
Regra do visual (manual técnico): a cor diz o nível, fio preto separa, letra monoespaçada só em rótulo e número.
"""
import math, subprocess
from pathlib import Path
import engenharia_ia as T
from desenhos import desenhos

AQUI = Path(__file__).parent
PDF = AQUI.parent / "docs" / "trilhas-de-carreira-em-ia.pdf"
ONDA = '<svg class="onda" viewBox="0 0 48 32"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>'

# (nível, frase de quem está nele, etapas)
NIVEIS = [("Iniciante", "Nunca programei, ou só segui tutorial.", (0,)),
 ("Intermediário", "Já programo, mas ainda não coloquei IA num sistema.", (1, 2, 3)),
 ("Avançado", "Tenho um sistema com IA e não sei medir se ele acerta.", (4, 5)),
 ("Profissional", "Já meço a qualidade e quero abrir para outras pessoas.", (6,))]
COR = ["#FFC83D", "#FF6B2C", "#B3224A", "#14171A"]
TXT = ["#14171A", "#14171A", "#fff", "#fff"]
# (nome, o que faz, quanto programa, quanta matemática), de 0 a 3
TRILHAS = [
 ("Engenharia de IA", "Cria assistentes, buscas e agentes com modelos prontos.", 3, 1),
 ("Automação com IA", "Liga planilha, e-mail e CRM a modelos de IA.", 1, 0),
 ("Análise de dados", "Responde perguntas do negócio com dados.", 2, 1),
 ("Engenharia de dados", "Leva dados de vários sistemas a um lugar confiável.", 3, 1),
 ("Ciência de dados", "Cria modelos que preveem ou classificam.", 3, 3),
 ("IA na sua profissão", "Usa IA no trabalho que você já faz, com conferência.", 0, 0),
]
CURTO = ["Código", "Modelos", "API", "Busca", "Avaliação", "Agentes", "Produção"]
DEPOIS = {"E": "", "I": "pode ficar para depois", "O": "opcional"}

# ---------- numeração: abertura da etapa, depois 2 assuntos por página (3 quando a etapa tem 3) ----------
E, N = T.ETAPAS, len(T.ETAPAS)
nivel = [next(k for k, x in enumerate(NIVEIS) if i in x[2]) for i in range(N)]
grupos = lambda a: [a] if len(a) == 3 else [a[k:k+2] for k in range(0, len(a), 2)]
pg_etapa, n = [], 5
for e in E:
    pg_etapa.append(n); n += 1 + len(grupos(e["assuntos"]))
P_PAGOS, P_CERT, P_PLANO, P_FONTES = n, n + 1, n + 3, n + 4
TOTAL = sum(len(e["assuntos"]) for e in E)
H = [e["horas"] for e in E]
HORAS = sum(H)

paginas = []
def pag(corpo, id="", esq="", dir='<a href="#mapa">Ver o mapa</a>', cls="", pe=""):
    n = len(paginas) + 1
    paginas.append(f'<section class="{cls}" id="{id or f"p{n}"}"><div class="l"><span>{esq}</span><span>{dir}</span></div>{corpo}<div class="pe"><span>{pe}</span><span>{n}</span></div></section>')
F = lambda t, u: f'<a href="{u}">{t}</a>'
linha = lambda rot, corpo: f'<div class="fx"><b>{rot}</b><div>{corpo}</div></div>'
item = lambda nome, link, preco, *ps: linha(preco, f'<h3>{F(nome, link)}</h3><p>{" ".join(p for p in ps if p)}</p>')
ck = lambda xs: '<ul class="ck">' + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"

# ---------- capa: a altura da barra são as horas, cada quadrado é um assunto ----------
g = ""
for i, e in enumerate(E):
    x, h = i * 70, H[i] * 4.3
    g += f'<rect x="{x}" y="{340-h}" width="58" height="{h}" fill="{COR[nivel[i]] if nivel[i] < 3 else "#fff"}"/><text x="{x}" y="{331-h}" font-size="18" fill="#fff">{H[i]}h</text><text x="{x}" y="388" font-size="11.4" fill="#c9cdd0">{CURTO[i]}</text>'
    g += "".join(f'<rect x="{x+.8+k*14.8}" y="352" width="12" height="12" fill="none" stroke="#fff" stroke-width="1.5"/>' for k in range(len(e["assuntos"])))
paginas.append(f'<section class="capa" id="p1"><div class="l"><span>{ONDA}provavelmente</span><span>12/2026</span></div><h1>O que estudar para trabalhar com IA</h1><p>{TOTAL} assuntos e {N} projetos em engenharia de IA. A altura é o tempo de estudo, e cada quadrado é um assunto.</p><svg class="g" viewBox="0 0 478 392" font-family="M" font-weight="500">{g}</svg></section>')

# ---------- níveis ----------
m = "".join(f'<div class="h">{i+1}</div>' for i in range(N))
for k, (nm, frase, ets) in enumerate(NIVEIS):
    m += f'<a class="n" href="#e{ets[0]+1}"><h2>{nm}</h2><p>“{frase}”</p><small>pág. {pg_etapa[ets[0]]}, {sum(H[ets[0]:])} h até o fim</small></a>'
    m += "".join(f'<div class="q {"f" if nivel[i] < k else "a" if nivel[i] == k else "v"}"><u style="{f"background:{COR[k]}" if nivel[i] == k else ""}"></u></div>' for i in range(N))
pag(f'<h1>Ache o seu nível</h1><div class="mt"><div class="h"></div>{m}</div>', id="sumario", esq="Níveis", dir="Etapas", pe='Cor: comece por aqui. Hachura: você já sabe.')
med = lambda v: '<span class="med">' + "".join(f'<i class="{"c" if k < v else ""}"></i>' for k in range(3)) + "</span>"
pag('<h1>As seis trilhas</h1><p class="lead">Esta edição traz a primeira completa. Se você não quer programar, olhe a 2 e a 6.</p><div class="tri"><div class="cb"><span></span><span>Programar</span><span>Matemática</span></div>' + "".join(f'<div class="{"on" if k == 0 else ""}"><span><h2>{a}</h2><p>{b}</p></span>{med(c)}{med(d)}</div>' for k, (a, b, c, d) in enumerate(TRILHAS)) + '</div>', id="trilhas", esq="Trilhas")

# ---------- mapa ----------
pag('<h1>O mapa</h1><div class="mapa">' + "".join(f'<div class="et"><a class="n" style="background:{COR[nivel[i]]};color:{TXT[nivel[i]]}" href="#e{i+1}">{i+1}</a><div><h2><a href="#e{i+1}">{e["nome"]}</a></h2><div class="cx">' + "".join(f'<a class="{"" if a[1] == "E" else "dep"}" href="#e{i+1}a{j+1}">{a[0]}</a>' for j, a in enumerate(e["assuntos"])) + '</div></div></div>' for i, e in enumerate(E)) + '</div>', id="mapa", esq="Mapa", dir="Toque para abrir", cls="pmapa", pe="Tracejado: pode ficar para depois.")

# ---------- etapas ----------
def trilho(i):
    return '<div class="trk">' + "".join(f'<i style="flex:{h};{f"background:{COR[nivel[k]]};border-color:{COR[nivel[k]]}" if k <= i else ""}{";opacity:.3" if k < i else ""}"></i>' for k, h in enumerate(H)) + '</div>'
def pago(x):
    if not x: return ''
    nome, link, idioma, preco, *_ = T.PAGOS[x[0]]
    if len(x) == 3: nome, link = f"{nome.split(',')[0]}: {x[1]}", x[2]
    return linha("Pago", f'{F(nome, link)}{" (inglês)" if idioma == "EN" else ""}, {preco.replace(" ", "&nbsp;")}')
def assunto(i, j, a):
    nm, nv, texto, estudar, gratis, pg = a
    dep = f'<em>{DEPOIS[nv]}</em>' if DEPOIS[nv] else ''
    lk = '<ul class="lk">' + "".join(f"<li>{F(t, u)}" + (" <i>(inglês)</i>" if l == "en" else "") + "</li>" for l, t, u in gratis) + "</ul>"
    return f'<article id="e{i+1}a{j+1}"><h2>{nm}{dep}</h2><p class="ds">{texto}</p>{linha("Estudar", ck(estudar))}{linha("Grátis", lk)}{pago(pg)}</article>'
for i, e in enumerate(E):
    nome, desc, reqs = e["projeto"]
    k = nivel[i]
    assert len(paginas) + 1 == pg_etapa[i]
    pag(f'{trilho(i)}<h1>{e["nome"].replace(" (RAG)", "")}</h1><p class="o">{e["objetivo"]}</p><figure style="background:{COR[k]}">{desenhos(COR[k], TXT[k])[i]}</figure><div id="e{i+1}p">{linha("Projeto", f"<h2>{nome}</h2><p>{desc}</p>")}{linha("Pronto quando", ck(reqs))}</div>', id=f"e{i+1}", esq=f"Etapa {i+1} de {N}", dir=f"{NIVEIS[k][0]}, {e['horas']} h", cls="ab")
    j = 0
    for gr in grupos(e["assuntos"]):
        pag("".join(assunto(i, j + q, a) for q, a in enumerate(gr)), esq=f'<i class="qd" style="background:{COR[k]}"></i>Etapa {i+1}. {e["nome"].replace(" (RAG)", "")}', cls=f"as t{len(gr)}")
        j += len(gr)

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
CSS = "".join(letra("S", "ibm-plex-sans-condensed", w) for w in (400, 500, 600, 700)) + letra("M", "ibm-plex-mono", 500) + '''@page{size:148mm 236mm;margin:0}
*{box-sizing:border-box;margin:0}html{print-color-adjust:exact;-webkit-print-color-adjust:exact}a{color:inherit;text-decoration-thickness:.25mm;text-underline-offset:.7mm}ul{list-style:none;padding:0}i{font-style:normal}
:root{--p:#14171A;--m:#5a6268;--f:.3mm solid #14171A}
section{width:148mm;height:236mm;position:relative;overflow:hidden;break-after:page;padding:11mm 12mm 0;background:#F8F8F8;color:var(--p);font:400 13pt/1.42 S;display:flex;flex-direction:column}section:last-child{break-after:auto}p{text-wrap:pretty}
.l,.pe{font:500 9pt/1 M;display:flex;justify-content:space-between}.l .onda{width:8mm;vertical-align:-1.4mm;margin-right:2mm;fill:none;stroke:#fff;stroke-width:5;stroke-linecap:round}.pe{position:absolute;left:12mm;right:12mm;bottom:7.5mm}.qd{display:inline-block;width:2.6mm;height:2.6mm;margin-right:2mm;vertical-align:-.1mm}
h1,h2,h3{font-weight:600;letter-spacing:-.025em;line-height:1.02}h1{font-size:37pt;margin:10mm 0 5mm;text-wrap:balance}h2 a,h3 a{text-decoration:none}.lead{font-size:14.4pt;line-height:1.36;margin-bottom:6mm}
.capa{background:var(--p);color:#fff}.capa h1{font-size:52pt;letter-spacing:-.035em;margin:12mm 0 5mm}.capa p{font-size:14.4pt;line-height:1.36;max-width:104mm;color:#c9cdd0}.g{width:100%;display:block;margin-top:auto;margin-bottom:9mm}
.mt{display:grid;grid-template-columns:1fr repeat(7,8.6mm);gap:0 1mm;flex:1;margin-bottom:16mm;grid-template-rows:auto repeat(4,1fr)}.mt .h{font:500 9.4pt/1 M;padding-bottom:2.4mm;text-align:center}.mt .n{border-top:var(--f);padding:3.6mm 5mm 0 0;text-decoration:none}.mt h2{font-size:21pt}.mt p{font-size:12.6pt;line-height:1.3;margin-top:1.8mm}.mt small{font:500 9pt/1 M;color:var(--m);display:block;margin-top:2.8mm}.mt .q{border-top:var(--f);padding:3.6mm 0 4mm}.mt u{display:block;height:100%}.mt .f u{background:repeating-linear-gradient(135deg,#14171a45 0 .25mm,transparent .25mm 1.7mm)}.mt .v u{border:.25mm solid #14171a40}
.tri{flex:1;display:flex;flex-direction:column;margin-bottom:16mm}.tri>div{flex:1;display:grid;grid-template-columns:1fr 20mm 20mm;gap:4mm;align-items:center;border-top:var(--f)}.tri .cb{flex:none;border:0;font:500 9pt/1 M;padding-bottom:2.4mm}.tri .on{background:#FF6B2C;margin:0 -12mm;padding:0 12mm;border:0}.tri .on+div{border:0}.tri h2{font-size:18pt;margin-bottom:1mm}.tri p{font-size:12.4pt;line-height:1.3}.med{display:flex;gap:1mm}.med i{width:5.4mm;height:5.4mm;border:.3mm solid var(--p)}.med .c{background:var(--p)}
.pmapa h1{margin:8mm 0 5mm}.mapa{flex:1;display:flex;flex-direction:column;justify-content:space-between;margin-bottom:15mm}.et{display:grid;grid-template-columns:11mm 1fr;gap:4mm;border-top:var(--f);padding-top:2.2mm}.et .n{font:500 13pt/1 M;display:grid;place-items:center;text-decoration:none}.et h2{font-size:15.4pt;margin-bottom:1.8mm}.cx{display:grid;grid-template-columns:1fr 1fr;gap:1.1mm}.cx a{font-size:11.6pt;font-weight:500;line-height:1.1;text-decoration:none;background:#ebecec;border:.3mm solid #ebecec;padding:.9mm 2mm 1.1mm}.cx .dep{background:none;border:.3mm dashed #7d858a}
.trk{display:flex;gap:1mm;margin-top:4mm}.trk i{height:2.6mm;border:.25mm solid #14171a55}
.ab h1{font-size:42pt;letter-spacing:-.035em;margin:8mm 0 3.4mm}.o{font-size:14.6pt;line-height:1.34}figure{margin:auto -12mm;padding:6mm 12mm}.ab .fx{padding:2mm 0}.ab .fx:first-child{border:0}figure svg{display:block;width:100%}.ab>div:nth-last-child(2){margin-bottom:15mm}
.fx{display:grid;grid-template-columns:28mm 1fr;gap:4mm;border-top:var(--f);padding:2.5mm 0}.fx>b{font:500 9.4pt/1.35 M;padding-top:.8mm}.fx h2{font-size:18pt;margin-bottom:1.4mm}.fx h3{font-size:14.6pt;line-height:1.12;margin-bottom:.6mm}.fx h3 a,.dest h2 a{text-decoration:underline;text-decoration-thickness:.25mm}
.ck li{padding-left:6mm;position:relative;line-height:1.34;margin-bottom:.7mm}.ck li:before{content:"";position:absolute;left:0;top:1.05mm;width:2.8mm;height:2.8mm;border:.3mm solid var(--p)}.lk li{font-weight:600;line-height:1.34;margin-bottom:.7mm}.lk i{font-weight:400;color:var(--m)}
.as article{flex:1 0 auto}.as article:first-of-type{margin-top:8mm}.as{padding-bottom:14mm}.as article>h2{font-size:26pt;margin-bottom:3mm}.as em{display:block;font:500 9.4pt/1 M;letter-spacing:0;color:#B3224A;margin-top:2mm}.ds{margin-bottom:4mm}.as .fx{padding:2.1mm 0}.as .fx:last-child{padding-bottom:4mm}
.t3{font-size:12pt;line-height:1.36}.t3 article{display:grid;grid-template-columns:1fr 1fr;gap:0 6mm;align-content:start}.t3 article:first-of-type{margin-top:7mm}.t3 article>h2{font-size:21pt;margin-bottom:1.6mm}.t3 article>h2,.t3 .ds,.t3 .fx:nth-child(5){grid-column:1/3}.t3 .ds{margin-bottom:2.6mm}.t3 .fx{display:block;padding:1.6mm 0 1mm}.t3 .fx>b{display:block;padding:0 0 1mm}.t3 .fx:nth-child(5){display:grid;padding:1.4mm 0}.t3 .fx:last-child{padding-bottom:3mm}
.dest{background:#FF6B2C;margin:0 -12mm 3mm;padding:5mm 12mm 5.4mm;display:grid;grid-template-columns:28mm 1fr;gap:4mm}.dest b{font:500 12pt/1.3 M;padding-top:.6mm}.dest h2{font-size:20pt;margin-bottom:1.6mm}.dest+.fx{border:0}.tab p{font-size:12.6pt;line-height:1.36}.tab .lead{font-size:14.4pt}.tab strong{font-weight:600}.tab p+p{margin-top:.8mm}
.pg h1{margin:8mm 0 3mm}.pg .lead{margin-bottom:4mm}.pg .dest,.pg .fx{grid-template-columns:26mm 1fr;gap:3mm}.pg .fx{padding:1.8mm 0}.pg .dest{padding:4mm 12mm;margin-bottom:1.6mm}.pg .dest h2{font-size:17.4pt;white-space:nowrap}.pg p:not(.lead){font-size:11.9pt;line-height:1.3}
.c2 h1{font-size:29pt}.c2 h2{font-size:16pt;margin:4mm 0 2.4mm}.c2 h1{margin-bottom:2mm}.c2 .fx{padding:1.35mm 0}.c2 .fx p{font-size:12pt;line-height:1.3}.c2 .fx h3{font-size:13.6pt}
.leg{font:500 9.4pt/1 M!important;margin-bottom:3.4mm}.leg i{display:inline-block;width:3mm;height:3mm;margin:0 1.6mm 0 0;vertical-align:-.3mm}.leg i+i{margin-left:5mm}.br{display:flex;align-items:center;gap:2mm}.br u{height:5mm;flex:none;max-width:72%}.br+.br{margin-top:1mm}.br b{font:500 9pt/1 M;white-space:nowrap}
b,strong{font-weight:600}'''
html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>O que estudar para trabalhar com IA</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>'
(AQUI / "trilhas.html").write_text(html, encoding="utf-8")
subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", (AQUI / "trilhas.html").as_uri()], check=True, capture_output=True)
print(len(paginas), "páginas,", TOTAL, "assuntos,", HORAS, "horas,", PDF.stat().st_size // 1024, "KB")
