"""Gera docs/trilhas-de-carreira-em-ia.pdf. Precisa do Google Chrome.

Cada trilha é um arquivo como engenharia_ia.py. O diagrama, o índice e a lista final saem dos mesmos dados.
"""
import math, subprocess
from pathlib import Path
import engenharia_ia as T

AQUI = Path(__file__).parent
PDF = AQUI.parent / "docs" / "trilhas-de-carreira-em-ia.pdf"
NIVEL = {"E": ("Essencial", "ess"), "I": ("Importante", "imp"), "O": ("Opcional", "opc")}
LOGO = '<svg class="ondas" viewBox="0 0 48 32"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>'

TRILHAS = [
 ("Engenharia de IA", "Cria aplicações com modelos prontos: assistentes, buscas e agentes ligados aos sistemas da empresa.", "Sim, todo dia", "Pouca", "Engenharia de IA, desenvolvimento com LLM", "Já programa ou quer aprender a construir software"),
 ("Automação com IA", "Liga ferramentas como planilha, e-mail e CRM a modelos de IA, com pouco código.", "Um pouco", "Não", "Análise de automação, analista de IA júnior", "Conhece bem um processo e quer entrar por uma empresa menor"),
 ("Análise de dados", "Responde perguntas do negócio com SQL, planilhas e painéis.", "SQL, depois Python", "Estatística básica", "Análise de dados, BI", "Vive em planilha e gosta de explicar números"),
 ("Engenharia de dados", "Leva dados de vários sistemas até um lugar confiável, na hora certa.", "Sim, todo dia", "Pouca", "Engenharia de dados", "Gosta de infraestrutura e de organizar sistemas"),
 ("Ciência de dados e machine learning", "Cria modelos que preveem ou classificam, e mede se funcionam.", "Sim, todo dia", "Bastante", "Ciência de dados, engenharia de ML", "Gosta de matemática e de experimento"),
 ("IA na sua profissão", "Usa IA para melhorar o trabalho que você já faz, com conferência e regras de uso.", "Não", "Não", "O seu cargo atual, com IA", "Tem uma profissão e não quer trocar de área"),
]

paginas = []
def pag(corpo, cls="", topo="", id=""):
    n = len(paginas) + 1
    paginas.append(f'<section class="{cls}" id="{id or f"p{n}"}"><header><span>{topo}</span></header>{corpo}<footer><a href="#diagrama">Ver o diagrama</a><span>provavelmente.com</span><b>{n}</b></footer></section>')
    return n

nivel = lambda k: f'<span class="nv {NIVEL[k][1]}">{NIVEL[k][0]}</span>'

# ---------- numeração das páginas da trilha ----------
P_INICIO = 8                       # primeira etapa
pg_etapa, pg_assunto, p = {}, {}, P_INICIO
for i, e in enumerate(T.ETAPAS):
    pg_etapa[i] = p; p += 1
    for j in range(len(e["assuntos"])): pg_assunto[i, j] = p + j // 2
    p += math.ceil(len(e["assuntos"]) / 2)
P_PLANO, P_ENTREVISTA, P_LISTA, P_FONTES = p, p + 1, p + 2, p + 3
TOTAL = sum(len(e["assuntos"]) for e in T.ETAPAS)
HORAS = sum(e["horas"] for e in T.ETAPAS)

# ---------- abertura ----------
paginas.append(f'''<section class="capa" id="p1"><div class="marca">{LOGO}provavelmente</div><h1>Trilhas de carreira em IA</h1><p class="sub">O que estudar, em que ordem e o que construir em cada etapa.</p>
<div class="indice">{"".join(f'<div class="{"on" if k == 0 else ""}"><b>{k+1}</b><span>{t[0]}</span><i>{"trilha completa" if k == 0 else ""}</i></div>' for k, t in enumerate(TRILHAS))}</div><p class="ed">Edição de dezembro de 2026</p></section>''')
pag(f'''<h1>Como usar este guia</h1><p class="lead">Escolha uma trilha, siga as etapas na ordem e faça o projeto de cada uma antes de avançar. O projeto mostra se você aprendeu.</p>
<h2>Os três níveis</h2><div class="niveis"><div>{nivel("E")}<p>Sem isso, a etapa seguinte trava.</p></div><div>{nivel("I")}<p>Faz diferença no trabalho. Dá para voltar depois do projeto.</p></div><div>{nivel("O")}<p>Estude quando um projeto ou uma vaga pedir.</p></div></div>
<h2>O que há em cada assunto</h2><dl class="def"><dt>O que é</dt><dd>Uma explicação curta, sem supor que você já conhece os termos.</dd><dt>Por que importa</dt><dd>Onde isso aparece no trabalho.</dd><dt>Você sabe quando</dt><dd>Tarefas para conferir se dá para seguir. Se já faz todas, pule o assunto.</dd><dt>Onde estudar</dt><dd>Material gratuito, com o idioma marcado. {"<b>PT</b>"} é português, <b>EN</b> é inglês.</dd><dt>Vagas</dt><dd>Em quantas das 12 vagas analisadas o assunto aparece. A lista está na página {P_FONTES}.</dd></dl>
<p class="nota">As horas são estimativas nossas e mudam conforme a sua experiência. Os níveis combinam o que as vagas pedem com o que cada etapa exige.</p>''', topo="Guia")
pag('<h1>As seis trilhas</h1><p class="lead">Elas dividem assuntos, então dá para mudar no caminho sem perder o que estudou.</p><div class="cards">' + "".join(f'<div class="{"on" if k == 0 else ""}"><b>{k+1}. {t[0]}</b><p>{t[1]}</p><small>Nomes nas vagas: {t[4]}</small></div>' for k, t in enumerate(TRILHAS)) + '</div>', topo="Guia")
pag('<h1>Qual combina com você</h1><p class="lead">Comece pelo que você já sabe. A trilha mais curta costuma ser a que aproveita a sua experiência.</p><table class="comp"><tr><th style="width:32mm">Trilha</th><th style="width:22mm">Programa?</th><th>Matemática?</th><th>Combina com quem</th></tr>' + "".join(f'<tr><td><b>{t[0]}</b></td><td>{t[2]}</td><td>{t[3]}</td><td>{t[5]}</td></tr>' for t in TRILHAS) + '''</table>
<div class="dado"><b>7 em cada 8</b><p>anúncios que pediam IA no Brasil em 2025 eram para usar a tecnologia em outra função. Só um em cada oito era para desenvolver. Por isso, a trilha 6 merece ser considerada antes de uma mudança de carreira.</p></div>''', topo="Guia")
pag(f'''<div class="num">Trilha 1</div><h1 class="g">Engenharia de IA</h1><p class="lead">Quem trabalha nessa área pega modelos prontos e constrói produtos com eles. O trabalho é de software: integrar, testar, publicar e acompanhar.</p>
<div class="stats"><div><b>{TOTAL}</b><span>assuntos em {len(T.ETAPAS)} etapas</span></div><div><b>{len(T.ETAPAS)}</b><span>projetos para mostrar</span></div><div><b>{HORAS} h</b><span>estimadas, a partir do zero</span></div></div>
<h2>O que muda em relação às outras</h2><dl class="def"><dt>Ciência de dados</dt><dd>Cria e avalia modelos com os dados da empresa. Exige mais estatística.</dd><dt>Engenharia de dados</dt><dd>Prepara os dados que todas as outras áreas usam.</dd><dt>Automação</dt><dd>Resolve com ferramentas prontas o que não precisa de um sistema próprio.</dd></dl>
<h2>O que esperar do mercado</h2><p>O cargo liderou a lista de empregos em alta do LinkedIn no Brasil em 2026. Quem chegou a ele tinha, em média, 3,6 anos de experiência, vindo principalmente de software e dados.</p><p>No guia salarial de 2027 da Robert Half, a faixa vai de R$ 20.300 a R$ 28.200 por mês. São contratações de uma consultoria, não uma referência para o primeiro emprego.</p><p>Existem vagas júnior, e cinco delas estão na nossa análise. Estágio em desenvolvimento ou em dados também é um caminho.</p>''', topo="Trilha 1 · Engenharia de IA")
mx = 12
pag('<h1>O que 12 vagas pedem</h1><p class="lead">Lemos 12 anúncios brasileiros de 2026, de júnior a sênior, e contamos cada assunto citado como requisito ou diferencial.</p><div class="graf">' + "".join(f'<div><span>{a}</span><i><u style="width:{v/mx*100}%"></u></i><b>{v}</b></div>' for a, v in T.VAGAS_ITENS) + f'</div><p class="nota">É uma amostra pequena e não representa todo o mercado. Para a sua cidade ou área, repita a contagem com dez vagas que você queria. Links na página {P_FONTES}.</p>', topo="Trilha 1 · Engenharia de IA")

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
        s.append(caixa(CX, py, 42, "proj", [f'Projeto: {e["projeto"][0]}'], f"e{i+1}", 17, 310))
        y = py + 42 + 34
    fim = y - 34
    alt_total = y + 22
    leg = "".join(f'<g class="d{c}"><rect x="{22+k*128}" y="118" width="116" height="32" rx="8"/><text x="{80+k*128}" y="139" text-anchor="middle">{t}</text></g>' for k, (t, c) in enumerate(NIVEL.values())) + '<g class="proj"><rect x="406" y="118" width="164" height="32" rx="8"/><text x="488" y="139" text-anchor="middle">Projeto da etapa</text></g>'
    svg = f'<svg viewBox="0 0 {W} {alt_total}"><path class="spine" d="M{CX} {topo_spine+20}V{fim-10}"/><g class="lig">{"".join(linhas)}</g><text class="tit" x="22" y="58">Engenharia de IA</text><text class="st" x="22" y="90">Siga de cima para baixo. Toque num assunto para abrir a página dele.</text>{leg}{"".join(s)}</svg>'
    return svg, alt_total / 4
svg, ALT = diagrama()
paginas.append(f'<section class="diag" id="diagrama" style="height:{ALT}mm">{svg}</section>')

# ---------- etapas ----------
for i, e in enumerate(T.ETAPAS):
    nome, desc, reqs = e["projeto"]
    assert len(paginas) + 1 == pg_etapa[i]
    lis = "".join(f'<a href="#e{i+1}a{j+1}"><b>{i+1}.{j+1}</b><span>{a[0]}</span>{nivel(a[1])}<i>{pg_assunto[i, j]}</i></a>' for j, a in enumerate(e["assuntos"]))
    pag(f'<div class="num">Etapa {i+1} de {len(T.ETAPAS)} · cerca de {e["horas"]} horas</div><h1>{e["nome"]}</h1><p class="lead">{e["objetivo"]}</p><div class="lista">{lis}</div><div class="projeto"><small>Projeto da etapa</small><h2>{nome}</h2><p>{desc}</p><ul class="ck">{"".join(f"<li>{r}</li>" for r in reqs)}</ul></div>', topo="Trilha 1 · Engenharia de IA", id=f"e{i+1}")
    blocos = []
    for j, (nm, nv, vg, oq, pq, sabe, links) in enumerate(e["assuntos"]):
        selo = f'<span class="vg">{vg} de 12 vagas</span>' if vg is not None else ""
        blocos.append(f'<article id="e{i+1}a{j+1}"><div class="cab"><b>{i+1}.{j+1}</b><h2>{nm}</h2></div><div class="tags">{nivel(nv)}{selo}</div><p>{oq}</p><p><strong>Por que importa.</strong> {pq}</p><div class="duas"><div><h3>Você sabe quando consegue</h3><ul class="ck">{"".join(f"<li>{x}</li>" for x in sabe)}</ul></div><div><h3>Onde estudar</h3>{"".join(f"""<a class="lk" href="{u}"><i>{l.upper()}</i><span>{t}</span></a>""" for l, t, u in links)}</div></div></article>')
    for k in range(0, len(blocos), 2):
        pag("".join(blocos[k:k+2]), cls="assuntos", topo=f'Etapa {i+1} · {e["nome"]}')

# ---------- fechamento ----------
assert len(paginas) + 1 == P_PLANO
def semanas(h, desde): return math.ceil(sum(e["horas"] for e in T.ETAPAS[desde:]) / h)
pag('<h1>Quanto tempo leva</h1><p class="lead">Escolha um ritmo que você consiga manter. A conta usa as horas estimadas de cada etapa, com os projetos.</p><table class="comp tempo"><tr><th>Ritmo</th><th>Do zero</th><th>Já programo (da etapa 2)</th></tr>' + "".join(f'<tr><td><b>{h} horas por semana</b></td><td>{semanas(h,0)} semanas</td><td>{semanas(h,1)} semanas</td></tr>' for h in (5, 10, 15)) + '''</table>
<h2>Uma semana que funciona</h2><dl class="def"><dt>Metade do tempo</dt><dd>Um assunto novo, com o material indicado.</dd><dt>A outra metade</dt><dd>O projeto da etapa, desde o primeiro dia.</dd><dt>No fim da semana</dt><dd>Publique o que fez e anote o que travou.</dd></dl>
<h2>Quando começar a se candidatar</h2><p>Para estágio e júnior, depois da etapa 4, com dois projetos publicados. Continue as etapas 5 a 7 durante o processo, porque elas rendem boas conversas de entrevista.</p>
<h2>O que pode ficar para depois</h2><p>Os cinco assuntos opcionais e uma segunda nuvem. Se o tempo estiver curto, faça só os essenciais e os sete projetos.</p>''', topo="Trilha 1 · Engenharia de IA")
pag('<h1>Portfólio e entrevista</h1><h2>A página de cada projeto</h2><p>Quem avalia tem poucos minutos. Responda nesta ordem:</p><ol class="ord"><li>Qual problema resolve, e para quem</li><li>Como testar, com link ou vídeo curto</li><li>Qual foi o resultado, em número</li><li>O que ainda falha e o que você faria em seguida</li></ol><h2>Perguntas para treinar</h2><div class="perg">' + "".join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in T.ENTREVISTA) + '</div>', topo="Trilha 1 · Engenharia de IA")
pag(f'<h1>Acompanhe o seu progresso</h1><p class="lead">Marque o assunto quando conseguir fazer as tarefas dele, não quando terminar o curso. O asterisco indica assunto opcional.</p><div class="prog">' + "".join(f'<div><h3>{i+1}. {e["nome"]}</h3>{"".join(f"""<a href="#e{i+1}a{j+1}"><i></i>{a[0]}{" *" if a[1] == "O" else ""}</a>""" for j, a in enumerate(e["assuntos"]))}<a href="#e{i+1}" class="pj"><i></i>Projeto: {e["projeto"][0]}</a></div>' for i, e in enumerate(T.ETAPAS)) + '</div>', topo="Trilha 1 · Engenharia de IA")
F = lambda t, u: f'<a href="{u}">{t}</a>'
pag(f'''<h1>Fontes e método</h1><h2>As 12 vagas</h2><p class="vagas">{" · ".join(F(a, b) for a, b in T.VAGAS)}</p><p>Anúncios lidos em 28 de dezembro de 2026. Alguns já estão encerrados. Um assunto conta quando aparece como requisito, diferencial ou no título. A escolha dependeu do que estava aberto para leitura, então não é uma amostra aleatória.</p>
<h2>Os números</h2><p><b>7 em cada 8 anúncios são para usar IA.</b> 159.561 de 182.256 anúncios de 2025. {F("PwC Brasil, Barômetro de Empregos de IA 2026", "https://www.pwc.com.br/pt/estudos/servicos/consultoria-negocios/2026/barometro-empregos-ia-2026.pdf")}</p>
<p><b>3,6 anos de experiência.</b> {F("Lista Empregos em Alta do LinkedIn, na Forbes", "https://forbes.com.br/carreira/2026/01/empregos-em-alta-para-2026-linkedin-lista-as-profissoes-que-mais-crescem-no-brasil/")}</p>
<p><b>R$ 20.300 a R$ 28.200.</b> Salário-base mensal, sem bônus. {F("Robert Half, Guia Salarial 2027", "https://www.roberthalf.com/br/pt/sobre-robert-half/imprensa/guiasalarial2027roberthalf")}</p>
<p>Os números técnicos têm o link no próprio assunto.</p>
<h2>O que é opinião nossa</h2><p>A ordem das etapas, os níveis, as horas, os projetos e as perguntas de entrevista.</p><h2>Encontrou um erro?</h2><p>Links e ferramentas mudam. Escreva para contato@provavelmente.com.</p>''', cls="fontes", topo="Trilha 1 · Engenharia de IA")
assert len(paginas) == P_FONTES

CSS = f'''@font-face{{font-family:B;src:url(../docs/letra.woff2);font-weight:400 800}}@page{{size:148mm 210mm;margin:0}}@page diag{{size:148mm {ALT}mm;margin:0}}''' + '''*{box-sizing:border-box;margin:0}html{print-color-adjust:exact;-webkit-print-color-adjust:exact}a{color:inherit}ul,ol{list-style:none;padding:0}
section{width:148mm;height:210mm;position:relative;overflow:hidden;break-after:page;padding:9mm 12mm 16mm;font:500 10.6pt/1.42 B;color:#0F1418;background:#FBFAF6;display:flex;flex-direction:column}section:last-child{break-after:auto}
header{font-size:9pt;font-weight:700;color:#5b646b;margin-bottom:6mm;line-height:1}footer{position:absolute;left:12mm;right:12mm;bottom:7mm;display:grid;grid-template-columns:1fr auto 1fr;font-size:9pt;line-height:1;color:#5b646b;border-top:.25mm solid #0f141826;padding-top:2.6mm}footer b{text-align:right;color:#0F1418}
h1{font-size:25pt;line-height:1.04;letter-spacing:-.035em;font-weight:800;margin-bottom:4mm;text-wrap:balance}h1.g{font-size:38pt}h2{font-size:13.5pt;line-height:1.15;letter-spacing:-.02em;font-weight:800;margin:5.5mm 0 2mm}h3{font-size:9.6pt;line-height:1.2;font-weight:800;margin-bottom:1.6mm}p+p{margin-top:2.2mm}
.lead{font-size:12.2pt;line-height:1.38;margin-bottom:3mm;text-wrap:pretty}.nota{font-size:9.4pt;line-height:1.38;color:#454e55;margin-top:auto!important;padding-top:4mm}.num{font-weight:800;font-size:10.6pt;color:#A84610;margin-bottom:2mm}
.nv,.vg{display:inline-block;font-size:8.6pt;line-height:1;font-weight:800;padding:1.2mm 2.2mm 1.5mm;border-radius:1.2mm;border:.35mm solid #0F1418;white-space:nowrap}.ess{background:#E0793A;border-color:#E0793A}.imp{background:#fff}.opc{background:none;border-style:dashed;border-color:#5b646b;color:#3a4248}.vg{border-color:transparent;background:#0f141812}
.ondas{width:9mm;fill:none;stroke:#0F1418;stroke-width:5;stroke-linecap:round}.capa{background:#E0793A;padding:12mm}.marca{display:flex;align-items:center;gap:2.4mm;font-weight:800;font-size:15pt;letter-spacing:-.03em}.capa h1{font-size:47pt;line-height:.98;margin:19mm 0 6mm}.sub{font-size:16pt;line-height:1.3;max-width:105mm}.indice{margin-top:auto;border-top:.5mm solid #0F1418}.indice div{display:grid;grid-template-columns:9mm 1fr auto;padding:2.2mm 0 2.5mm;border-bottom:.25mm solid #0f141866;font-size:13pt;line-height:1.2;font-weight:500}.indice .on{font-weight:800}.indice i{font-style:normal;font-size:10.6pt}.ed{margin-top:5mm;font-size:10.6pt}
.niveis{display:grid;gap:2.4mm}.niveis div{display:grid;grid-template-columns:26mm 1fr;align-items:center;justify-items:start;gap:4mm}.def{display:grid;grid-template-columns:33mm 1fr;gap:2mm 4mm}.def dt{font-weight:800}.def dd{margin:0}
.cards{display:grid;gap:2mm;flex:1;min-height:0;font-size:10pt;line-height:1.32}.cards div{background:#F1EFE9;border-radius:2.5mm;padding:1.6mm 4.5mm 2mm;align-content:center;display:grid}.cards .on{background:#E0793A}.cards b{font-size:12.6pt;line-height:1.2;letter-spacing:-.02em}.cards p{margin:.3mm 0 .6mm}.cards small{font-size:9.2pt}
.comp{border-collapse:collapse;width:100%;font-size:10pt;line-height:1.3;margin-top:2mm}.comp th{text-align:left;font-weight:800;border-bottom:.5mm solid #0F1418;padding:0 3mm 1.8mm 0}.comp td{border-bottom:.25mm solid #0f141833;padding:1.9mm 3mm 2.1mm 0;vertical-align:top}.tempo{font-size:11.4pt}
.dado{margin-top:auto;background:#F1EFE9;border-radius:2.5mm;padding:3mm 5mm;display:grid;grid-template-columns:33mm 1fr;gap:4mm;align-items:center}.dado b{white-space:nowrap;font-size:17pt;line-height:1;letter-spacing:-.03em}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:1mm}.stats div{background:#F1EFE9;border-radius:2.5mm;padding:3mm 4mm}.stats b{display:block;font-size:21pt;line-height:1.1;letter-spacing:-.03em}.stats span{font-size:9.4pt;line-height:1.25;display:block}
.graf{display:grid;gap:1.5mm;margin-top:1mm}.graf div{display:grid;grid-template-columns:46mm 1fr 7mm;align-items:center;gap:3mm;font-size:10.4pt;line-height:1.1}.graf i{height:5.6mm;background:#0f14180d}.graf u{display:block;height:100%;background:#E0793A}.graf b{text-align:right}
.lista{border-top:.5mm solid #0F1418;margin-top:1mm}.lista a{display:grid;grid-template-columns:9mm 1fr auto 8mm;gap:2mm;align-items:center;text-decoration:none;border-bottom:.25mm solid #0f141833;padding:1.45mm 0 1.65mm;font-size:11pt;line-height:1.2}.lista i{font-style:normal;text-align:right;color:#5b646b}
.projeto{background:#0F1418;color:#fff;border-radius:3mm;padding:5mm 6mm;margin-top:auto}.projeto h2{margin:.5mm 0 1.5mm;font-size:16pt}.projeto small{color:#F3A775;font-weight:800;font-size:9.6pt}.projeto .ck{margin-top:2.4mm}.ck{display:grid;gap:1.1mm}.ck li{position:relative;padding-left:5.4mm;line-height:1.34}.ck li:before{content:"";position:absolute;left:0;top:.75mm;width:3mm;height:3mm;border:.4mm solid currentColor;border-radius:.6mm}
.assuntos{padding-bottom:15mm}.assuntos header{margin-bottom:4.5mm}article{flex:1 1 50%;min-height:0;display:flex;flex-direction:column}article+article{border-top:.5mm solid #0F1418;padding-top:4mm}.cab{display:flex;gap:3mm;align-items:baseline}.cab b{font-size:12pt;color:#A84610}.cab h2{margin:0;font-size:18pt;letter-spacing:-.03em}.tags{display:flex;gap:2mm;margin:2mm 0 2.4mm}article p{font-size:10.3pt;line-height:1.38;text-wrap:pretty}article p+p{margin-top:1.6mm}.duas{display:grid;grid-template-columns:1fr 1fr;gap:6mm;margin-top:3mm;font-size:9.7pt;line-height:1.32}
.lk{display:grid;grid-template-columns:7.5mm 1fr;align-items:start;gap:1.5mm;margin-bottom:1.7mm;line-height:1.3}.lk span{text-decoration:underline;text-decoration-thickness:.25mm;text-underline-offset:.6mm}.lk i{font-style:normal;font-weight:800;font-size:8pt;line-height:1;text-align:center;background:#0f141812;border-radius:.9mm;padding:1mm 0 1.2mm}
.ord{counter-reset:o;display:grid;gap:1.4mm;margin-top:2mm}.ord li{counter-increment:o;padding-left:7mm;position:relative}.ord li:before{content:counter(o);position:absolute;left:0;font-weight:800;color:#A84610}.perg{display:grid;gap:1.5mm;flex:1;min-height:0;align-content:space-between}.perg div{border-top:.25mm solid #0f141833;padding-top:1.4mm;line-height:1.34}.perg b{font-size:11.4pt}.perg p{margin:.4mm 0 0}
.prog{columns:3;column-gap:5mm;font-size:9pt;line-height:1.2;margin-top:1mm}.prog div{break-inside:avoid;margin-bottom:4mm}.prog h3{font-size:10.4pt;margin-bottom:1.2mm}.prog a{display:grid;grid-template-columns:5.2mm 1fr;text-decoration:none;padding:.45mm 0}.prog i{width:3mm;height:3mm;border:.35mm solid #0F1418;border-radius:.6mm;margin-top:.5mm}.pj{font-weight:800}
.fontes{font-size:10.2pt}.vagas{line-height:1.6}
.diag{page:diag;padding:0;background:#F1EFE9}.diag svg{display:block;width:100%;height:100%;font-family:B}.diag a{text-decoration:none}.diag text{font-size:14.6px;font-weight:800;letter-spacing:-.015em}.diag .tit{font-size:43px;letter-spacing:-.04em}.diag .st{font-size:16px;font-weight:500}.spine{stroke:#0F1418;stroke-width:5;fill:none}.lig path{stroke:#0F1418;stroke-width:2.2;fill:none}.lig .tr{stroke-dasharray:5 5;stroke:#5b646b}
.dess rect{fill:#E0793A}.dimp rect{fill:#FBFAF6;stroke:#0F1418;stroke-width:2.2}.dopc rect{fill:#F1EFE9;stroke:#5b646b;stroke-width:2;stroke-dasharray:6 4}.etapa rect{fill:#0F1418}.etapa text{fill:#fff}.etapa text:first-of-type{fill:#F3A775}.proj rect{fill:#F6C453;stroke:none}'''
html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Trilhas de carreira em IA</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>'
(AQUI / "trilhas.html").write_text(html, encoding="utf-8")
subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", (AQUI / "trilhas.html").as_uri()], check=True, capture_output=True)
print(len(paginas), "páginas,", TOTAL, "assuntos,", HORAS, "horas,", PDF.stat().st_size // 1024, "KB")
