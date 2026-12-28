"""Gera docs/trilhas-de-carreira-em-ia.pdf. Precisa do Google Chrome.

Cada trilha é um arquivo como engenharia_ia.py. O diagrama e as etapas saem dos mesmos dados.
"""
import json, math, subprocess
from pathlib import Path
import engenharia_ia as T

AQUI = Path(__file__).parent
PDF = AQUI.parent / "docs" / "trilhas-de-carreira-em-ia.pdf"
NIVEL = {"E": ("Essencial", "ess"), "I": ("Importante", "imp"), "O": ("Opcional", "opc")}
LOGO = '<svg class="ondas" viewBox="0 0 48 32"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>'

TRILHAS = [
 ("Engenharia de IA", "Cria aplicações com modelos prontos: assistentes, buscas e agentes.", "Todo dia", "Pouca", "Já programa ou quer construir software"),
 ("Automação com IA", "Liga planilha, e-mail e CRM a modelos de IA.", "Um pouco", "Não", "Conhece bem um processo de trabalho"),
 ("Análise de dados", "Responde perguntas do negócio com dados.", "SQL e Python", "Básica", "Vive em planilha e gosta de explicar números"),
 ("Engenharia de dados", "Leva dados de vários sistemas a um lugar confiável.", "Todo dia", "Pouca", "Gosta de infraestrutura e organização"),
 ("Ciência de dados e machine learning", "Cria modelos que preveem ou classificam.", "Todo dia", "Bastante", "Gosta de matemática e de experimento"),
 ("IA na sua profissão", "Usa IA no trabalho que você já faz, com conferência.", "Não", "Não", "Não quer trocar de área"),
]

# nomes em linguagem simples, os mesmos da página /guia do site
SIMPLES = [e["nome"] for e in json.loads((AQUI.parent / "guia.json").read_text(encoding="utf-8"))["etapas"]]

# ---------- numeração: cada etapa ocupa duas páginas ----------
P_INICIO, N = 6, len(T.ETAPAS)
pg_etapa = {i: P_INICIO + 2 * i for i in range(N)}
P_PAGOS = P_INICIO + 2 * N
P_CERT, P_PLANO, P_FORA, P_FONTES = P_PAGOS + 2, P_PAGOS + 4, P_PAGOS + 5, P_PAGOS + 6
TOTAL = sum(len(e["assuntos"]) for e in T.ETAPAS)
HORAS = sum(e["horas"] for e in T.ETAPAS)

paginas = []
def pag(corpo, cls="", topo="", id=""):
    n = len(paginas) + 1
    # menu igual em todas as páginas, com o lugar atual marcado
    et = (n - P_INICIO) // 2 + 1 if P_INICIO <= n < P_PAGOS else 0
    aqui = "inicio" if n <= 4 else et or ("pagos" if n < P_CERT else "cert" if n < P_PLANO else "plano" if n == P_PLANO else "")
    itens = [("inicio", "Início", "sumario"), ("diag", "Mapa", "diagrama")] + [(i, str(i), f"e{i}") for i in range(1, N + 1)] + [("pagos", "Cursos", "pagos"), ("cert", "Certificados", "cert"), ("plano", "Ritmo", "plano")]
    menu = "".join(f'<a href="#{h}" class="{"on" if k == aqui else ""}">{t}</a>' for k, t, h in itens)
    paginas.append(f'<section class="{cls}" id="{id or f"p{n}"}"><header><nav>{menu}</nav></header>{corpo}<footer><span>{topo}</span><b>{n}</b></footer></section>')
    return n

nivel = lambda k: f'<span class="nv {NIVEL[k][1]}">{NIVEL[k][0]}</span>'
F = lambda t, u: f'<a href="{u}">{t}</a>'
fonte = lambda l, t, u: f'<a class="lk" href="{u}"><i>{l}</i><span>{t}</span></a>'
def pago(x):
    if not x: return ''
    nome, link, idioma, preco, *_ = T.PAGOS[x[0]]
    if len(x) == 3: nome, link = f"{nome.split(',')[0]}: {x[1]}", x[2]
    return f'<div class="pago"><b>Pago</b><span><a href="{link}">{nome}</a></span><i>{idioma}</i><a class="vl" href="#pagos">{preco}</a></div>'

TR = "Trilha 1 · Engenharia de IA"

# ---------- abertura ----------
paginas.append(f'''<section class="capa" id="p1"><div class="marca">{LOGO}provavelmente</div><h1>Trilhas de carreira em IA</h1><p class="sub">O que estudar, onde estudar de graça, o que vale pagar e quais certificados fazer.</p>
<div class="indice">{"".join(f'<div class="{"on" if k == 0 else ""}"><b>{k+1}</b><span>{t[0]}</span><i>{"trilha completa" if k == 0 else ""}</i></div>' for k, t in enumerate(TRILHAS))}</div><p class="ed">Edição de dezembro de 2026</p></section>''')
sit = [("Nunca programei", "Faça a etapa 1 com calma. Ela é a mais longa.", "e1", pg_etapa[0]), ("Já programo", "Pule para a etapa 2. Ela leva cerca de 12 horas.", "e2", pg_etapa[1]), ("Já uso IA dentro de um programa", "Confira a etapa 3 e veja o que falta.", "e3", pg_etapa[2]), ("Já tenho um sistema com IA", "Vá para a etapa 5 e meça se ele acerta.", "e5", pg_etapa[4]), ("Não quero programar", "Compare as seis trilhas antes de seguir.", "p3", 3), ("Só quero saber de cursos e certificados", "Veja o que vale pagar e o que evitar.", "pagos", P_PAGOS)]
pag('<h1>Comece por aqui</h1><p class="lead">Toque na frase que mais parece com você.</p><div class="sit">' + "".join(f'<a href="#{h}"><span><b>{t}</b>{d}</span><i>pág. {n}</i></a>' for t, d, h, n in sit) + '''</div><h2>Como não se perder</h2><ul class="dicas"><li>O menu no topo leva para qualquer parte. O número é a etapa.</li><li>Faça um assunto por vez. Marque quando conseguir fazer, não quando terminar o curso.</li><li>Sem tempo? Faça só os assuntos com a etiqueta <span class="nv ess">Essencial</span> e os projetos.</li><li>Quando um assunto não tem a linha <b>Pago</b>, a fonte grátis basta.</li></ul>''', topo="Comece por aqui", id="sumario")
pag('<h1>As seis trilhas</h1><p class="lead">Só a trilha 1 está completa nesta edição.</p><table class="comp trilhas"><tr><th>Trilha</th><th style="width:23mm">Programa?</th><th style="width:23mm">Matemática?</th></tr>' + "".join(f'<tr class="{"on" if k == 0 else ""}"><td><b>{k+1}. {t[0]}</b><br>{t[1]} <i>Para quem {t[4][0].lower()}{t[4][1:]}.</i></td><td>{t[2]}</td><td>{t[3]}</td></tr>' for k, t in enumerate(TRILHAS)) + '</table>', topo="Guia")
pag(f'''<div class="num">Trilha 1</div><h1 class="g">Engenharia de IA</h1><p class="lead">Quem trabalha nessa área pega modelos prontos e constrói produtos com eles. O trabalho é de software: integrar, testar, publicar e acompanhar.</p>
<div class="stats"><div><b>{TOTAL}</b><span>assuntos em {N} etapas</span></div><div><b>{N}</b><span>projetos para mostrar</span></div><div><b>{HORAS} h</b><span>estimadas, a partir do zero</span></div></div>
<h2>Seis palavras que você vai ver</h2><dl class="def pal"><dt>Modelo</dt><dd>O que gera a resposta, como o GPT ou o Gemini.</dd><dt>API</dt><dd>O jeito de um programa pedir algo a outro.</dd><dt>Prompt</dt><dd>As instruções que você escreve para o modelo.</dd><dt>Token</dt><dd>Um pedaço de texto. É a unidade que você paga.</dd><dt>RAG</dt><dd>Buscar um trecho e mandar junto com a pergunta.</dd><dt>Agente</dt><dd>Um sistema em que o modelo escolhe o próximo passo.</dd></dl>
<h2>O que esperar</h2><p>O cargo liderou a lista de empregos em alta do LinkedIn no Brasil em 2026. Quem chegou a ele tinha, em média, 3,6 anos de experiência. No guia da Robert Half, a faixa vai de R$&nbsp;20.300 a R$&nbsp;28.200 por mês, mas não é salário de primeiro emprego.</p>''', topo=TR)

# ---------- diagrama: uma página comprida ----------
def diagrama():
    W, CX, LARG = 592, 296, 172        # 4 unidades por milímetro
    y, s, linhas = 178, [], []
    def quebra(t, n):
        out = [""]
        for w in t.split():
            if len(out[-1]) + len(w) + 1 > n and out[-1]: out.append(w)
            else: out[-1] = (out[-1] + " " + w).strip()
        return out
    def caixa(x, y, h, cls, ls, href, dy=17, larg=LARG):
        t = "".join(f'<text x="{x}" y="{y + h/2 + 5.5 - (len(ls)-1)*dy/2 + k*dy}" text-anchor="middle">{l}</text>' for k, l in enumerate(ls))
        return f'<a href="#{href}" class="{cls}"><rect x="{x-larg/2}" y="{y}" width="{larg}" height="{h}" rx="9"/>{t}</a>'
    topo_spine = y
    for i, e in enumerate(T.ETAPAS):
        n = len(e["assuntos"]); lin = math.ceil(n / 2); alt = 57
        bloco = lin * alt
        cy = y + bloco / 2
        for j, a in enumerate(e["assuntos"]):
            esq = j < lin
            x = 22 + LARG/2 if esq else W - 22 - LARG/2
            ay = y + (j if esq else j - lin) * alt
            lado = x + LARG/2 if esq else x - LARG/2
            meio = CX - 84 if esq else CX + 84
            linhas.append(f'<path class="{"tr" if a[1] == "O" else ""}" d="M{meio} {cy}C{(meio+lado)/2} {cy} {(meio+lado)/2} {ay+23} {lado} {ay+23}"/>')
            s.append(caixa(x, ay, 46, "d" + NIVEL[a[1]][1], quebra(a[0], 21), f"e{i+1}a{j+1}"))
        ls = quebra(e["nome"], 17)
        s.append(caixa(CX, cy - 33 , 66, "etapa", [f'Etapa {i+1}'] + ls, f"e{i+1}", 17 if len(ls) < 3 else 15, 168))
        py = y + bloco + 8
        s.append(caixa(CX, py, 42, "proj", [f'Projeto: {e["projeto"][0]}'], f"e{i+1}p", 17, 310))
        y = py + 42 + 34
    fim = y - 34
    alt_total = y + 22
    leg = "".join(f'<g class="d{c}"><rect x="{22+k*128}" y="118" width="116" height="32" rx="8"/><text x="{80+k*128}" y="139" text-anchor="middle">{t}</text></g>' for k, (t, c) in enumerate(NIVEL.values())) + '<g class="proj"><rect x="406" y="118" width="164" height="32" rx="8"/><text x="488" y="139" text-anchor="middle">Projeto da etapa</text></g>'
    svg = f'<svg viewBox="0 0 {W} {alt_total}"><path class="spine" d="M{CX} {topo_spine+20}V{fim-10}"/><g class="lig">{"".join(linhas)}</g><text class="tit" x="22" y="58">Engenharia de IA</text><a href="#sumario"><text class="st" x="570" y="54" text-anchor="end" text-decoration="underline">Voltar ao início</text></a><text class="st" x="22" y="90">Siga de cima para baixo. Toque num assunto para abrir a página dele.</text>{leg}{"".join(s)}</svg>'
    return svg, alt_total / 4
svg, ALT = diagrama()
paginas.append(f'<section class="diag" id="diagrama" style="height:{ALT}mm">{svg}</section>')

# ---------- etapas ----------
def assunto(i, j, a):
    nm, nv, texto, estudar, gratis, pg = a
    return f'<article id="e{i+1}a{j+1}"><div class="cab"><b>{i+1}.{j+1}</b><h2>{nm}</h2>{nivel(nv)}</div><p>{texto}</p><div class="duas"><div><h3>O que estudar</h3><ul class="ck">{"".join(f"<li>{x}</li>" for x in estudar)}</ul></div><div><h3>Grátis</h3>{"".join(fonte(l.upper(), t, u) for l, t, u in gratis)}</div></div>{pago(pg)}</article>'
for i, e in enumerate(T.ETAPAS):
    nome, desc, reqs = e["projeto"]
    assert len(paginas) + 1 == pg_etapa[i]
    b = [assunto(i, j, a) for j, a in enumerate(e["assuntos"])]
    corte = (len(b) + 1) // 2
    pag(f'<div class="ab"><div class="num">Etapa {i+1} · {e["horas"]} h · {SIMPLES[i]}</div><h1>{e["nome"]}</h1><p class="lead">{e["objetivo"]}</p></div>' + "".join(b[:corte]), cls="assuntos", topo=TR, id=f"e{i+1}")
    pag("".join(b[corte:]) + e.get("extra", "") + f'<div class="projeto" id="e{i+1}p"><small>Projeto da etapa {i+1}</small><h2>{nome}</h2><p>{desc}</p><ul class="ck">{"".join(f"<li>{r}</li>" for r in reqs)}</ul></div>', cls="assuntos", topo=f'Etapa {i+1} · {e["nome"]}')

# ---------- pagos ----------
assert len(paginas) + 1 == P_PAGOS
def linhas_pagos(ks): return "".join(f'<div><div class="tp"><a href="{p[1]}">{p[0]}</a><b>{p[3]}</b></div><p>{p[4]}</p><p><strong>Quando vale.</strong> {p[5]}</p></div>' for p in (T.PAGOS[k] for k in ks))
pag('<h1>O que vale pagar</h1><p class="lead">Dá para fazer a trilha inteira de graça. Pague por organização, correção ou tempo, uma coisa de cada vez.</p><h2>Escolha pelo seu bolso</h2><dl class="def bolso"><dt>R$ 0</dt><dd>As fontes gratuitas de cada assunto e os sete projetos.</dd><dt>R$ 163</dt><dd>O livro Engenharia de IA. É a nossa recomendação para quase todo mundo.</dd><dt>R$ 387</dt><dd>Os três livros, para quem começa do zero.</dd><dt>R$ 1.464 por ano</dt><dd>Alura, se você só mantém o ritmo com aulas em português.</dd></dl><h2>Livros</h2><div class="pagos">' + linhas_pagos(["livro", "python", "sql"]) + '</div>', topo="Cursos e livros pagos", id="pagos")
pag('<h1>Cursos e assinaturas</h1><div class="pagos">' + linhas_pagos(["alura", "asimov", "dlai"]) + '</div><p class="nota">Preços consultados entre novembro e 28 de dezembro de 2026. Mudam com promoção e câmbio, então confira antes de comprar. Nenhum link daqui paga comissão.</p>', topo="Cursos e livros pagos")

# ---------- certificados ----------
cert = lambda c: f'<div><div class="tp"><a href="{c[1]}">{c[0]}</a><b>{c[2]}</b></div><p><strong>Prova em {c[3].lower()}.</strong> {c[4]}</p>' + (f'<p><strong>Nossa opinião.</strong> {c[5]}</p>' if len(c) > 5 else "") + '</div>'
pag('<h1>Os melhores certificados</h1><p class="lead">Certificado ajuda a passar por um filtro, mas não substitui projeto. Faça um só, depois da etapa 4, na ferramenta que a empresa que você quer usa.</p><h2>Para quem já constrói</h2><div class="pagos">' + "".join(map(cert, T.CERT_VALE)) + '</div>', topo="Certificados", id="cert")
pag('<h1>Começo, grátis e o que evitar</h1><h2>Para quem está começando</h2><div class="pagos">' + "".join(map(cert, T.CERT_INICIO)) + '</div><h2>Certificados gratuitos</h2><div class="esp">' + "".join(f'<p><b>{F(a, b)}.</b> {c}</p>' for a, b, c in T.CERT_GRATIS) + '</div><h2>Espere ou evite</h2><div class="esp ap">' + "".join(f'<p><b>{F(a, c)}.</b> {b}</p>' for a, b, c in T.CERT_ESPERE) + '</div>', topo="Certificados")

# ---------- fechamento ----------
assert len(paginas) + 1 == P_PLANO
def semanas(h, desde): return math.ceil(sum(e["horas"] for e in T.ETAPAS[desde:]) / h)
pag('<h1>Ritmo, portfólio e entrevista</h1><table class="comp tempo"><tr><th>Ritmo</th><th>Do zero</th><th>Já programo</th></tr>' + "".join(f'<tr><td><b>{h} h por semana</b></td><td>{semanas(h,0)} semanas</td><td>{semanas(h,1)} semanas</td></tr>' for h in (5, 10, 15)) + '''</table><p style="margin-top:2.5mm">Candidate-se depois da etapa 4, com dois projetos publicados.</p>
<h2>A página de cada projeto</h2><ol class="ord"><li>Qual problema resolve, e para quem</li><li>Como testar, com link ou vídeo curto</li><li>Qual foi o resultado, em número</li><li>O que ainda falha</li></ol><h2>No currículo</h2><p>Use o seu número real: “Criei um assistente que responde sobre um edital e cita a página. Acertou 41 de 50 perguntas”.</p><h2>Na entrevista</h2>''' + "".join(f'<p><b>{a}</b> {b}</p>' for a, b in T.ENTREVISTA), topo=TR, id="plano")
pag(f'''<h1>O que ficou de fora</h1><p class="lead">Comparamos este guia com três roteiros parecidos e com dois levantamentos do que as empresas pedem. Estes assuntos aparecem por lá, e nós deixamos para depois.</p>
<div class="pagos"><div><div class="tp"><span>Treinar modelos com PyTorch</span></div><p>É a base da trilha 5, de ciência de dados. Para usar modelos prontos, a etapa 2 basta no começo.</p></div>
<div><div class="tp"><span>Kubernetes</span></div><p>Organiza muitos serviços ao mesmo tempo. As empresas pedem bastante, mas aprenda Docker primeiro, na etapa 7.</p></div>
<div><div class="tp"><span>TypeScript e React</span></div><p>Servem para fazer a tela do produto. Vale estudar se você quer trabalhar sozinho ou numa empresa pequena.</p></div>
<div><div class="tp"><span>Imagem, áudio e vídeo</span></div><p>A chamada é parecida com a de texto. Depois da etapa 3, teste com {F("este guia do Google", "https://ai.google.dev/gemini-api/docs/image-understanding")}, em inglês.</p></div></div>
<h2>O que fazemos diferente</h2><p>Avaliação tem uma etapa só dela. É ela que mostra, com número, se o seu projeto funciona.</p>
<h2>Com o que comparamos</h2><p>{F("roadmap.sh", "https://roadmap.sh/ai-engineer")}, {F("Dataquest", "https://www.dataquest.io/blog/ai-engineer-roadmap/")} e {F("KDnuggets", "https://www.kdnuggets.com/how-to-become-an-ai-engineer-in-2026-a-self-study-roadmap")}. Os levantamentos são {F("este, da Europa e dos EUA", "https://aishippingblog.com/p/what-1000-job-descriptions-reveal")} e {F("este, de um site de entrevistas", "https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l")}. Nenhum dos dois mede só o Brasil.</p>''', topo=TR, id="fora")
pag(f'''<h1>Fontes e método</h1><h2>Os números</h2>
<p><b>3,6 anos de experiência.</b> {F("Lista Empregos em Alta do LinkedIn, na Forbes", "https://forbes.com.br/carreira/2026/01/empregos-em-alta-para-2026-linkedin-lista-as-profissoes-que-mais-crescem-no-brasil/")}</p>
<p><b>R$ 20.300 a R$ 28.200.</b> Salário-base mensal, sem bônus. {F("Robert Half, Guia Salarial 2027", "https://www.roberthalf.com/br/pt/sobre-robert-half/imprensa/guiasalarial2027roberthalf")}</p>
<p><b>Falhas de busca e tokens de agentes.</b> Os links da Anthropic estão nos assuntos 4.2 e 6.4.</p>
<h2>Os preços</h2><p>Preço, idioma e regras das provas vieram das páginas oficiais, com duas exceções. O preço da Alura não abriu na página dela, então usamos {F("esta consulta de 3 de novembro", "https://www.sitesdetecnologia.com.br/alura-vale-a-pena/")}. O da AI-103 também não aparece na página da Microsoft. Os US$ 165 são {F("deste levantamento", "https://howtoai.com/ai-103-exam-cost/")}, que indica US$ 99 para o Brasil. Confirme ao agendar.</p><p>Os livros têm o preço da Martins Fontes Paulista. Impostos e câmbio podem aumentar os valores em dólar.</p>
<h2>O que é opinião nossa</h2><p>A ordem das etapas, os níveis, as horas, os projetos e as recomendações de curso e de certificado. Não fizemos todos os cursos pagos: a escolha usa o conteúdo publicado, o preço e o idioma.</p><h2>Encontrou um erro?</h2><p>Links e preços mudam. Escreva para contato@provavelmente.com.</p>''', cls="fontes", topo="Guia", id="fontes")
assert len(paginas) == P_FONTES

CSS = f'''@font-face{{font-family:B;src:url(../docs/letra.woff2);font-weight:400 800}}@font-face{{font-family:L;src:url(leitura.woff2);font-weight:200 800}}@page{{size:148mm 228mm;margin:0}}@page diag{{size:148mm {ALT}mm;margin:0}}''' + '''*{box-sizing:border-box;margin:0}html{print-color-adjust:exact;-webkit-print-color-adjust:exact}a{color:inherit}ul,ol{list-style:none;padding:0}
section{width:148mm;height:228mm;position:relative;overflow:hidden;break-after:page;padding:7mm 12mm 16mm;font:430 12.6pt/1.45 L;color:#0F1418;background:#FBFAF6;display:flex;flex-direction:column}section:last-child{break-after:auto}
header{font-size:10.7pt;font-weight:700;color:#5b646b;margin-bottom:5mm;line-height:1}footer{position:absolute;left:12mm;right:12mm;bottom:7mm;display:grid;grid-template-columns:1fr auto;font-size:10.7pt;line-height:1;color:#5b646b;border-top:.25mm solid #0f141826;padding-top:2.6mm}footer b{text-align:right;color:#0F1418}
h1{font-size:25pt;line-height:1.04;letter-spacing:-.035em;font-weight:800;margin-bottom:4mm;text-wrap:balance}h1.g{font-size:38pt}h2{font-size:14pt;line-height:1.15;letter-spacing:-.02em;font-weight:800;margin:5.5mm 0 2mm}h3{font-size:11.3pt;line-height:1.2;font-weight:800;margin-bottom:1.6mm}p+p{margin-top:2.2mm}
.lead{font-size:14.5pt;line-height:1.38;margin-bottom:3mm;text-wrap:pretty}.nota{font-size:11.1pt;line-height:1.38;color:#454e55;margin-top:auto!important;padding-top:4mm}.num{font-weight:800;font-size:12.6pt;color:#A84610;margin-bottom:2mm}
.nv,.vg{display:inline-block;font-size:9.8pt;line-height:1;font-weight:800;padding:1.2mm 2.2mm 1.5mm;border-radius:1.2mm;border:.35mm solid #0F1418;white-space:nowrap}.ess{background:#E0793A;border-color:#E0793A}.imp{background:#fff}.opc{background:none;border-style:dashed;border-color:#5b646b;color:#3a4248}.vg{border-color:transparent;background:#0f141812}
.ondas{width:9mm;fill:none;stroke:#0F1418;stroke-width:5;stroke-linecap:round}.capa{background:#E0793A;padding:12mm}.marca{display:flex;align-items:center;gap:2.4mm;font-weight:800;font-size:15pt;letter-spacing:-.03em}.capa h1{font-size:47pt;line-height:.98;margin:19mm 0 6mm}.sub{font-size:16pt;line-height:1.3;max-width:105mm}.indice{margin-top:auto;border-top:.5mm solid #0F1418}.indice div{display:grid;grid-template-columns:9mm 1fr auto;padding:2.2mm 0 2.5mm;border-bottom:.25mm solid #0f141866;font-size:13.5pt;line-height:1.2;font-weight:500}.indice .on{font-weight:800}.indice i{font-style:normal;font-size:12.6pt}.ed{margin-top:5mm;font-size:12.6pt}
.niveis{display:grid;gap:2.4mm}.niveis div{display:grid;grid-template-columns:26mm 1fr;align-items:center;justify-items:start;gap:4mm}.def{display:grid;grid-template-columns:33mm 1fr;gap:2mm 4mm}.def dt{font-weight:800}.def dd{margin:0}
.cards{display:grid;gap:2mm;flex:1;min-height:0;font-size:11.9pt;line-height:1.32}.cards div{background:#F1EFE9;border-radius:2.5mm;padding:1.6mm 4.5mm 2mm;align-content:center;display:grid}.cards .on{background:#E0793A}.cards b{font-size:13.1pt;line-height:1.2;letter-spacing:-.02em}.cards p{margin:.3mm 0 .6mm}.cards small{font-size:10.9pt}
.comp{border-collapse:collapse;width:100%;font-size:11.9pt;line-height:1.3;margin-top:2mm}.comp th{text-align:left;font-weight:800;border-bottom:.5mm solid #0F1418;padding:0 3mm 1.8mm 0}.comp td{border-bottom:.25mm solid #0f141833;padding:1.9mm 3mm 2.1mm 0;vertical-align:top}.tempo{font-size:13.5pt}
.dado{margin-top:auto;background:#F1EFE9;border-radius:2.5mm;padding:3mm 5mm;display:grid;grid-template-columns:33mm 1fr;gap:4mm;align-items:center}.dado b{white-space:nowrap;font-size:17pt;line-height:1;letter-spacing:-.03em}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:1mm}.stats div{background:#F1EFE9;border-radius:2.5mm;padding:3mm 4mm}.stats b{display:block;font-size:21pt;line-height:1.1;letter-spacing:-.03em}.stats span{font-size:11.1pt;line-height:1.25;display:block}
.graf{display:grid;gap:1.5mm;margin-top:1mm}.graf div{display:grid;grid-template-columns:46mm 1fr 7mm;align-items:center;gap:3mm;font-size:12.4pt;line-height:1.1}.graf i{height:5.6mm;background:#0f14180d}.graf u{display:block;height:100%;background:#E0793A}.graf b{text-align:right}
.lista{border-top:.5mm solid #0F1418;margin-top:1mm}.lista a{display:grid;grid-template-columns:9mm 1fr auto 8mm;gap:2mm;align-items:center;text-decoration:none;border-bottom:.25mm solid #0f141833;padding:1.45mm 0 1.65mm;font-size:13pt;line-height:1.2}.lista i{font-style:normal;text-align:right;color:#5b646b}
.projeto{background:#0F1418;color:#fff;border-radius:3mm;padding:5mm 6mm;margin-top:auto}.projeto h2{margin:.5mm 0 1.5mm;font-size:16pt}.projeto small{color:#F3A775;font-weight:800;font-size:11.3pt}.projeto .ck{margin-top:2.4mm}.ck{display:grid;gap:1.1mm}.ck li{position:relative;padding-left:5.4mm;line-height:1.34}.ck li:before{content:"";position:absolute;left:0;top:.75mm;width:3mm;height:3mm;border:.4mm solid currentColor;border-radius:.6mm}
.assuntos{padding-top:5.5mm;padding-bottom:14.5mm;justify-content:space-between}.assuntos header{margin-bottom:3.2mm}article{flex:0 0 auto;display:flex;flex-direction:column}article+article{margin-top:2mm;border-top:.5mm solid #0F1418;padding-top:2.6mm}.cab{display:flex;gap:3mm;align-items:baseline}.cab b{font-size:14.2pt;color:#A84610}.cab h2{margin:0;font-size:18pt;letter-spacing:-.03em}.tags{display:flex;gap:2mm;margin:2mm 0 2.4mm}article p{font-size:12.2pt;line-height:1.38;text-wrap:pretty}article p+p{margin-top:1.6mm}.duas{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:3mm;font-size:11.5pt;line-height:1.32}
.lk{display:grid;grid-template-columns:7.5mm 1fr;align-items:start;gap:1.5mm;margin-bottom:1.7mm;line-height:1.3}.lk span{text-decoration:underline;text-decoration-thickness:.25mm;text-underline-offset:.6mm}.lk i{font-style:normal;font-weight:800;font-size:9.1pt;line-height:1;text-align:center;background:#0f141812;border-radius:.9mm;padding:1mm 0 1.2mm}
.ord{counter-reset:o;display:grid;gap:1.4mm;margin-top:2mm}.ord li{counter-increment:o;padding-left:7mm;position:relative}.ord li:before{content:counter(o);position:absolute;left:0;font-weight:800;color:#A84610}.perg{display:grid;gap:1.5mm;flex:1;min-height:0;align-content:space-between}.perg div{border-top:.25mm solid #0f141833;padding-top:1.4mm;line-height:1.34}.perg b{font-size:13.5pt}.perg p{margin:.4mm 0 0}
.prog{columns:2;column-gap:8mm;font-size:11.9pt;line-height:1.25;margin-top:1mm}.prog div{break-inside:avoid;margin-bottom:3mm}.prog h3{font-size:13.5pt;margin-bottom:1.2mm}.prog a{display:grid;grid-template-columns:5.2mm 1fr;text-decoration:none;padding:.2mm 0}.prog i{width:3mm;height:3mm;border:.35mm solid #0F1418;border-radius:.6mm;margin-top:.5mm}.pj{font-weight:800}
.fontes{font-size:12.1pt}
.assuntos h1{margin-bottom:2.5mm}.assuntos .lead{font-size:13.3pt;margin-bottom:3.5mm}.assuntos .ab+article{border-top:.5mm solid #0F1418;padding-top:3.4mm}.cab .nv{margin-left:auto;align-self:center}.cab+p{margin-top:1.4mm}.assuntos .projeto{padding:3.4mm 5mm 3.8mm;margin-top:2.5mm}.assuntos .projeto h2{font-size:14.6pt}.assuntos .projeto p{font-size:12.2pt;line-height:1.36}.assuntos .duas{grid-template-columns:57mm 1fr;gap:4mm;margin-top:2mm}.assuntos .lk{margin-bottom:1.2mm}.assuntos .ck{gap:.9mm}.pago{display:grid;grid-template-columns:auto 1fr auto auto;gap:2mm;align-items:center;background:#F1EFE9;border-radius:1.2mm;padding:1.1mm 2.2mm 1.3mm;margin-top:2mm;font-size:11.5pt;line-height:1.25}.pago i{font-style:normal;font-weight:800;font-size:9.1pt}.pago .vl{font-weight:800;text-decoration:none;color:#A84610;white-space:nowrap}.pago span a{text-decoration-thickness:.25mm;text-underline-offset:.6mm}
header nav{display:flex;gap:1mm;align-items:center}header nav a{font-family:B;flex:1 1 auto;text-align:center;text-decoration:none;font-size:10.7pt;line-height:1;font-weight:700;color:#0F1418;background:#F1EFE9;border-radius:1.2mm;padding:1.5mm 1.4mm 1.8mm}header nav .on{background:#0F1418;color:#fff}
.trilhas{line-height:1.24;margin-top:0}.trilhas td{padding-block:1.4mm 1.7mm}.pal{grid-template-columns:19mm 1fr;gap:1.2mm 4mm}
.sit{display:grid;gap:1.8mm}.sit a{display:grid;grid-template-columns:1fr auto;gap:4mm;align-items:center;text-decoration:none;border:.5mm solid #0F1418;border-radius:2.5mm;padding:2mm 4mm 2.4mm;font-size:12.6pt;line-height:1.3}.sit b{display:block;font-size:13.5pt;line-height:1.2;letter-spacing:-.02em}.sit i{font-style:normal;font-weight:800;color:#A84610}.dicas{display:grid;gap:1.4mm}.dicas li{padding-left:5mm;position:relative}.dicas li:before{content:"";position:absolute;left:0;top:1.9mm;width:2mm;height:2mm;background:#E0793A;border-radius:50%}
.sum a{grid-template-columns:1fr 8mm;padding:1.05mm 0 1.25mm}.sum+h2{margin-top:4.5mm}.niveis{margin-top:3mm}.comp .on td{background:#E0793A33}.bolso dt{color:#A84610}
.pagos{display:grid;gap:2.6mm;margin-top:1mm}.pagos>div{border-top:.25mm solid #0f141833;padding-top:2mm;font-size:12.2pt;line-height:1.36}.pagos p+p{margin-top:.6mm}.tp{display:grid;grid-template-columns:1fr auto;gap:5mm;font-size:13.7pt;line-height:1.2;font-weight:800;margin-bottom:.8mm}.tp a{text-decoration-thickness:.25mm;text-underline-offset:.6mm}.tp b{color:#A84610}.esp p{font-size:12.2pt;line-height:1.36}.esp p+p{margin-top:1mm}
.ex{border-top:.5mm solid #0F1418;padding-top:2.6mm}.ex h2{margin:0 0 1mm}.ex p{font-size:12.2pt;line-height:1.36}
.diag{page:diag;padding:0;background:#F1EFE9}.diag svg{display:block;width:100%;height:100%;font-family:B}.diag a{text-decoration:none}.diag text{font-size:14.6px;font-weight:800;letter-spacing:-.015em}.diag .tit{font-size:43px;letter-spacing:-.04em}.diag .st{font-size:16px;font-weight:500}.spine{stroke:#0F1418;stroke-width:5;fill:none}.lig path{stroke:#0F1418;stroke-width:2.2;fill:none}.lig .tr{stroke-dasharray:5 5;stroke:#5b646b}
.dess rect{fill:#E0793A}.dimp rect{fill:#FBFAF6;stroke:#0F1418;stroke-width:2.2}.dopc rect{fill:#F1EFE9;stroke:#5b646b;stroke-width:2;stroke-dasharray:6 4}.etapa rect{fill:#0F1418}.etapa text{fill:#fff}.etapa text:first-of-type{fill:#F3A775}.proj rect{fill:#F6C453;stroke:none}
h1,h2,h3,dt,.num,.nv,.tp,.cab,.sit b,.stats b,.capa,footer,.pago .vl{font-family:B}
b,strong,.lk i{font-weight:750}.comp i{font-style:normal;color:#A84610}'''
html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Trilhas de carreira em IA</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>'
(AQUI / "trilhas.html").write_text(html, encoding="utf-8")
subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", (AQUI / "trilhas.html").as_uri()], check=True, capture_output=True)
print(len(paginas), "páginas,", TOTAL, "assuntos,", HORAS, "horas,", PDF.stat().st_size // 1024, "KB")
