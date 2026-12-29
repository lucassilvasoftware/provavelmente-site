"""Um desenho por etapa. Cada um mostra, com um exemplo inventado, a ideia principal da etapa.
Três cores: fundo (bg), traço (fg) e destaque do nível (ac), com a letra que vai em cima dele (on)."""

def desenhos(bg, fg, ac, on):
    papel, tinta = "#fff", "#14171A"
    def t(x, y, s, tam=18, cor=fg, peso=600, anc="start", fam="S", op=1):
        return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{cor}" font-weight="{peso}" text-anchor="{anc}" font-family="{fam}" opacity="{op}" xml:space="preserve">{s}</text>'
    def r(x, y, w, h, cor=fg, op=1):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}" opacity="{op}"/>'
    def q(x, y, w, h):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{fg}" stroke-width="2.4"/>'
    def seta(d):
        return f'<path d="{d}" stroke="{fg}" stroke-width="2.6" fill="none" marker-end="url(#s{bg[1:]})"/>'
    DEF = f'<defs><marker id="s{bg[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1L8 5L1 9" fill="none" stroke="{fg}" stroke-width="2"/></marker></defs>'
    svg = lambda c: f'<svg viewBox="0 0 488 210">{DEF}{c}</svg>'
    M = "M"

    # 1. um programa pequeno: resposta, erro tratado, teste
    l = [("$ python consulta.py 01310-100", 0), ("Avenida Paulista, São Paulo", 1), ("$ python consulta.py 123", 0), ("Esse CEP não existe. Confira.", 1), ("$ pytest", 0), ("5 passed", 1)]
    terminal = "".join(t(0, 24 + k*30 + (k//2)*12, s, 21 if f else 17, fg, 700 if f else 500, fam="S" if f else M, op=1 if f else .72) for k, (s, f) in enumerate(l))
    # 2. a próxima palavra mais provável
    prob = [("azul", 71), ("claro", 14), ("cinza", 9), ("verde", 1)]
    palavra = t(0, 34, "O céu está", 34, peso=700) + q(172, 4, 110, 38) + "".join(t(0, 87 + k*38, w, 20) + r(76, 68 + k*38, max(5, 350*p/71), 26, ac if k == 0 else fg, 1 if k == 0 else .22) + t(488, 87 + k*38, f"{p}%", 18, fam=M, peso=500, anc="end") for k, (w, p) in enumerate(prob))
    # 3. de mensagem solta para campos fixos
    campos = (("produto", "calabresa"), ("quantidade", "3"), ("data", "sexta"))
    pedido = r(0, 4, 262, 74, papel) + f'<path d="M22 77V98L46 77Z" fill="{papel}"/>' + t(18, 35, "oi! me vê 3 pizzas de", 20, tinta, 500) + t(18, 61, "calabresa pra sexta?", 20, tinta, 500) + seta("M276 42H350V84") + \
        "".join(r(216, 94 + k*38, 272, 1.6) + t(216, 121 + k*38, a, 16, fam=M, peso=500, op=.8) + r(340, 97 + k*38, 148, 33, ac) + t(350, 121 + k*38, b, 21, on, 700) for k, (a, b) in enumerate(campos)) + r(216, 208, 272, 1.6)
    # 4. acha o trecho no documento e cita a página
    linhas = "".join(r(18, 24 + k*19, w, 5, "#c4c8cb") for k, w in enumerate((120, 134, 96, 0, 0, 0, 128, 110, 134)) if w)
    busca = r(0, 0, 172, 210, papel) + linhas + r(10, 80, 152, 44, ac) + r(18, 92, 134, 5, on) + r(18, 107, 88, 5, on) + t(154, 200, "pág. 4", 13, tinta, 500, "end", M) + seta("M182 102H222") + \
        t(238, 46, "Até quando posso", 20, peso=500) + t(238, 71, "me inscrever?", 20, peso=500) + t(238, 114, "Até 12 de março.", 30, peso=700) + r(238, 134, 78, 30, ac) + t(277, 154, "pág. 4", 15, on, 500, "middle", M)
    # 5. 50 perguntas, 41 certas
    erros = (3, 11, 17, 22, 28, 34, 39, 41, 46)
    nota = "".join((q(1.5 + (k%10)*28, 5.5 + (k//10)*28, 19, 19) if k in erros else r((k%10)*28, 4 + (k//10)*28, 22, 22, ac)) for k in range(50)) + t(310, 84, "41", 104, peso=700) + t(310, 116, "certas em 50", 22, peso=600) + t(310, 142, "9 para corrigir", 22, peso=500) + t(0, 194, "Antes de mudar qualquer coisa, saiba de onde você partiu.", 18, peso=500)
    # 6. o ciclo do agente, com uma pessoa no fim
    cx = lambda x, s: q(x, 6, 128, 50) + t(x + 64, 38, s, 21, anc="middle")
    ciclo = cx(1.5, "Escolhe") + cx(180, "Executa") + cx(358.5, "Confere") + seta("M133 31H174") + seta("M311 31H352") + seta("M422 58V94H66V64") + t(244, 119, "repete até terminar ou bater no limite", 18, anc="middle", peso=500) + r(0, 148, 488, 54, ac) + t(244, 182, "Uma pessoa aprova o envio", 23, on, 700, "middle")
    # 7. gasto por dia, com teto
    gasto = [22, 30, 27, 41, 38, 52, 49, 66, 61, 74, 58, 63, 70, 67]
    ar = t(0, 20, "No ar há 14 dias", 24, peso=700) + t(488, 20, "gasto por dia", 15, fam=M, peso=500, anc="end") + f'<path d="M0 66H488" stroke="{fg}" stroke-width="2.4" stroke-dasharray="7 6"/>' + t(0, 58, "limite que você definiu", 17, peso=500) + "".join(r(k*35.4, 208 - g*1.75, 27, g*1.75, ac if g == 74 else fg, 1 if g == 74 else .3) for k, g in enumerate(gasto))
    return [svg(x) for x in (terminal, palavra, pedido, busca, nota, ciclo, ar)]
