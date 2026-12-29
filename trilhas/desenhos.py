"""Um desenho por etapa. Cada um mostra, com um exemplo inventado, a ideia principal da etapa."""
O, P, C, S = "#E0793A", "#0F1418", "#FBFAF6", "#8f999f"
CARA = f'<svg class="cara" viewBox="-50 -50 100 100"><circle r="47" fill="{C}" stroke="{P}" stroke-width="4"/><circle cx="-17" cy="-10" r="17" fill="#fff" stroke="{P}" stroke-width="3.6"/><circle cx="19" cy="-12" r="12" fill="#fff" stroke="{P}" stroke-width="3.6"/><circle r="6" cx="-24" cy="-4" fill="{P}"/><circle r="5.5" cx="24" cy="-15" fill="{P}"/><path d="M-20 24Q-8 14 2 23T24 19" fill="none" stroke="{P}" stroke-width="4.6" stroke-linecap="round"/></svg>'

def t(x, y, s, tam=17, cor=C, peso=600, anc="start", fam="B"):
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{cor}" font-weight="{peso}" text-anchor="{anc}" font-family="{fam}" xml:space="preserve">{s}</text>'
def r(x, y, w, h, cor, rx=8, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{cor}" {extra}/>'
def seta(x1, y1, x2, y2, cor=C):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{cor}" stroke-width="3" fill="none" marker-end="url(#s)"/>'
DEF = f'<defs><marker id="s" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M1 1L8 5L1 9" fill="none" stroke="{C}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>'
svg = lambda c, h=250: f'<svg viewBox="0 0 488 {h}">{DEF}{c}</svg>'
M = "Liberation Mono,monospace"

# 1. um programa pequeno: pergunta, erro tratado, histórico
terminal = "".join(f'<circle cx="{28+k*18}" cy="26" r="5.5" fill="{c}"/>' for k, c in enumerate((O, "#58626a", "#58626a"))) + \
 t(26, 74, "$ python consulta.py 01310-100", 17, S, 400, fam=M) + t(26, 104, "Avenida Paulista, São Paulo", 20, C, 700, fam=M) + \
 t(26, 146, "$ python consulta.py 123", 17, S, 400, fam=M) + t(26, 176, "Esse CEP não existe. Confira.", 20, O, 700, fam=M) + \
 t(26, 218, "$ pytest", 17, S, 400, fam=M) + t(134, 218, "5 passed", 17, C, 700, fam=M)
# 2. a próxima palavra mais provável
prob = [("azul", 71), ("claro", 14), ("cinza", 9), ("verde", 1)]
palavra = t(26, 52, "O céu está", 29, C, 800) + f'<rect x="184" y="24" width="112" height="36" rx="7" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="7 6"/>' + \
 "".join(t(26, 108 + k*36, w, 19, C, 700) + r(104, 91 + k*36, max(6, 290*p/71), 23, O if k == 0 else "#58626a", 5) + t(462, 109 + k*36, f"{p}%", 19, C, 700, "end") for k, (w, p) in enumerate(prob))
# 3. de mensagem solta para campos fixos
pedido = r(26, 26, 300, 70, C, 14) + f'<path d="M46 90L40 112L68 94Z" fill="{C}"/>' + t(44, 56, "oi! me vê 3 pizzas de", 18, P) + t(44, 80, "calabresa pra sexta?", 18, P) + \
 '<path d="M352 62H396V112" stroke="%s" stroke-width="3" fill="none" marker-end="url(#s)"/>' % C + \
 r(176, 128, 286, 98, "#232b31", 10) + "".join(t(196, 159 + k*27, a, 17, S, 400, fam=M) + t(330, 159 + k*27, b, 17, O, 700, fam=M) for k, (a, b) in enumerate((("produto", "calabresa"), ("quantidade", "3"), ("data", "sexta"))))
# 4. acha o trecho no documento e cita a página
linhas = "".join(r(44, 50 + k*20, w, 7, "#cfcabd", 3) for k, w in enumerate((120, 134, 96, 0, 0, 128, 110, 134)) if w)
busca = r(26, 24, 170, 202, C, 8) + linhas + r(38, 105, 146, 34, O, 4) + r(46, 112, 128, 6, P, 3) + r(46, 125, 84, 6, P, 3) + t(178, 214, "pág. 4", 13, P, 700, "end") + \
 seta(204, 122, 236, 122) + t(252, 60, "Até quando posso", 19, S) + t(252, 84, "me inscrever?", 19, S) + t(252, 130, "Até 12 de março.", 24, C, 800) + r(252, 150, 84, 31, O, 6) + t(294, 171, "pág. 4", 17, P, 800, "middle")
# 5. 50 perguntas, 41 certas
pontos = "".join((f'<circle cx="{38+(k%10)*26}" cy="{44+(k//10)*30}" r="9" fill="{C}"/>' if k not in (3, 11, 17, 22, 28, 34, 39, 41, 46) else f'<circle cx="{38+(k%10)*26}" cy="{44+(k//10)*30}" r="7.5" fill="none" stroke="{O}" stroke-width="3"/>') for k in range(50))
nota = pontos + t(320, 98, "41", 78, C, 800) + t(320, 132, "certas em 50", 20, C, 700) + t(320, 164, "9 para corrigir", 20, O, 700) + t(28, 218, "Antes de mudar qualquer coisa, saiba de onde você partiu.", 16, S)
# 6. o ciclo do agente, com uma pessoa no fim
cx = lambda x, y, s, cor=C, tx=P, w=128: r(x, y, w, 46, cor, 8) + t(x + w/2, y + 30, s, 18, tx, 700, "middle")
ciclo = cx(26, 40, "Escolhe") + cx(180, 40, "Executa") + cx(334, 40, "Confere") + seta(156, 63, 173, 63) + seta(310, 63, 327, 63) + \
 f'<path d="M398 92V122H90V96" stroke="{C}" stroke-width="3" fill="none" marker-end="url(#s)"/>' + t(244, 146, "repete até terminar ou bater no limite", 16, S, 600, "middle") + \
 cx(110, 176, "Uma pessoa aprova o envio", O, P, 268)
# 7. serviço no ar: gasto por dia, com teto
gasto = [22, 30, 27, 41, 38, 52, 49, 66, 61, 74, 58, 63, 70, 67]
ar = f'<circle cx="34" cy="38" r="7" fill="{O}"/>' + t(50, 45, "No ar há 14 dias", 21, C, 800) + t(462, 45, "gasto por dia", 16, S, 600, "end") + \
 f'<path d="M26 88H462" stroke="{O}" stroke-width="3" stroke-dasharray="8 7"/>' + t(26, 80, "limite que você definiu", 15, O, 700) + \
 "".join(r(26 + k*31.6, 226 - g*1.6, 24, g*1.6, C if g < 74 else O, 4) for k, g in enumerate(gasto))
DESENHOS = [svg(terminal, 240), svg(palavra, 240), svg(pedido), svg(busca), svg(nota, 240), svg(ciclo), svg(ar)]
