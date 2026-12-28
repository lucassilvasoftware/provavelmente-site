"""Gera docs/mapa-da-carreira-em-ia.pdf. Precisa do Google Chrome.

O roteiro é um mapa de metrô: cada linha parte de onde a pessoa está hoje, e todas passam pela
estação do teste. Os textos ficam em LINHAS; o desenho do mapa sai dos mesmos nomes de estação.
"""
import subprocess
from pathlib import Path

AQUI = Path(__file__).parent
PDF = AQUI.parent / "docs" / "mapa-da-carreira-em-ia.pdf"
TESTE = "TESTE"

# cor, cor do texto sobre ela, nome, quem embarca, tempo, estações, destino e a página de chegada
LINHAS = [
 dict(id="laranja", cor="#E0793A", tinta="#0F1418", nome="Linha Laranja", quem="Já tenho profissão", ex="Contabilidade, direito, saúde, vendas, escola…",
  tempo="Umas 6 semanas, com 3 horas por semana", destino="A pessoa da IA na sua área", curto=["A pessoa", "da IA na", "sua área"],
  estacoes=[
   ("A lista da semana", ["Lista da", "semana"], "Durante cinco dias, anota toda tarefa que se repete e quantos minutos ela leva.", "tem dez tarefas com o tempo do lado."),
   ("Uma tarefa só", ["Uma tarefa", "só"], "Escolhe uma que se repete, que dá para conferir e que não usa dado sigiloso.", "sabe dizer quem confere e como."),
   ("A instrução", ["A instrução"], "Escreve o pedido com o contexto, um exemplo do que entra e um do que deve sair.", "um colega usa sem te perguntar nada."),
   (TESTE, None, "Separa 20 casos antigos que você já resolveu. A IA refaz, e você compara.", "sabe quantos ela errou, e em quê."),
   ("Antes e depois", ["Antes e", "depois"], "Uma página: o tempo de antes, o de agora com a conferência, e o que a IA não deve fazer.", "seu chefe entende em dois minutos."),
  ],
  chegada="Você não precisa trocar de carreira.",
  texto="De cada oito anúncios que pedem IA no Brasil, sete são para usar IA dentro de outro trabalho. O que você já sabe da sua área é a parte que demora para aprender.",
  tabela=("Por onde começar", [("Contabilidade", "Classificar os lançamentos de um mês já fechado e comparar"), ("Atendimento", "Separar reclamações por assunto"), ("Escola", "Criar versões de uma prova, com gabarito conferido"), ("Direito", "Achar prazos num contrato público e checar no original"), ("Vendas", "Transformar anotação de reunião em próximos passos")]),
  pula=[("Python, por enquanto", "Só vale quando a tarefa pronta não couber mais na ferramenta."), ("Mudar o cargo no LinkedIn para “especialista em IA”", "Escreve o que você melhorou e quanto. Convence mais.")],
  busca="a sua profissão + “IA” ou “automação”"),
 dict(id="amarela", cor="#F6C453", tinta="#0F1418", nome="Linha Amarela", quem="Vivo em planilha", ex="Administrativo, financeiro, estoque, logística…",
  tempo="De 4 a 6 meses, com 1 hora por dia", destino="Análise de dados", curto=["Análise", "de dados"],
  estacoes=[
   ("Planilha sem gambiarra", ["Planilha sem", "gambiarra"], "Uma linha por registro, nada de célula mesclada. Tabela dinâmica e PROCX.", "refaz em dez minutos um relatório que levava uma tarde."),
   ("SQL", ["SQL"], "É a língua de fazer pergunta para banco de dados. Filtrar, agrupar e juntar tabelas.", "responde cinco perguntas do trabalho só com consultas."),
   ("Um painel, uma decisão", ["Um painel,", "uma decisão"], "No Power BI, uma tela que responde a uma pergunta. Não são catorze gráficos.", "alguém decide alguma coisa olhando para ele."),
   (TESTE, None, "Pede para a IA escrever a consulta e compara com um total que você já conferiu.", "pegou a IA errando uma conta e sabe explicar por quê."),
   ("Python para o repetido", ["Python para", "o repetido"], "Agora sim. Usa para juntar arquivos e limpar o que você limpava na mão.", "o relatório do mês sai com um comando."),
  ],
  chegada="Você já trabalha com dados. Só não te contaram.",
  texto="Analista de dados e BI é o cargo de tecnologia mais procurado no guia de 2027 da Robert Half. E, numa pesquisa com 3.200 pessoas da área, 54% não tinham experiência em TI antes.",
  tabela=("O que mostrar", [("A pergunta", "Por que o estoque acaba toda sexta?"), ("Os dados", "De onde vieram e o que você precisou arrumar"), ("A resposta", "Um gráfico, com a conta conferida"), ("A decisão", "O que mudou, ou deveria mudar")]),
  pula=[("Aprendizado de máquina", "Antes de prever o mês que vem, acerta a soma do mês passado."), ("Pós-graduação logo de cara", "58% da área têm uma. Ajuda depois, mas não substitui um caso para mostrar.")],
  busca="“analista de dados júnior”, “analista de BI”, “assistente de dados”"),
 dict(id="azul", cor="#275D8C", tinta="#FFFFFF", nome="Linha Azul", quem="Estou começando do zero", ex="Primeiro emprego, faculdade, recomeço…",
  tempo="De 4 a 6 meses, com 1 hora por dia", destino="Estágio ou júnior em automação", curto=["Estágio ou", "júnior em", "automação"],
  estacoes=[
   ("O básico de Python", ["O básico", "de Python"], "Variável, condição, repetição, lista e arquivo. Um curso só, até o fim.", "escreve 50 linhas sem copiar e explica cada uma."),
   ("Primeira API", ["Primeira", "API"], "API é o garçom: leva o seu pedido até o modelo e traz a resposta.", "seu programa lê dez mensagens de um arquivo e salva as respostas."),
   ("Um problema de alguém", ["Um problema", "de alguém"], "A padaria, o salão, a oficina. Pergunta o que é repetitivo e monta o mais simples possível.", "alguém de fora da sua família usou."),
   (TESTE, None, "Cinquenta mensagens inventadas, com a resposta certa do lado. Capricha nas difíceis.", "tem um número e a lista dos erros."),
   ("A vitrine", ["A vitrine"], "Publica no GitHub com uma página: qual era o problema, o que você fez e onde ainda falha.", "um estranho entende em um minuto."),
  ],
  chegada="Querem ver o que você fez. Até no estágio.",
  texto="Abri onze vagas de estágio e júnior em IA. É uma amostra pequena, mas olha o que elas pedem:",
  tabela=("Em 11 vagas de começo", [("9 vagas", "citam Python"), ("7 vagas", "citam API"), ("7 vagas", "citam n8n, Make ou outra ferramenta de automação"), ("8 vagas", "falam em curso. Em seis, dava para estar cursando")]),
  pula=[("Dez cursos ao mesmo tempo", "O segundo curso de Python ensina o mesmo que o primeiro. O projeto ensina o resto."), ("Matemática avançada", "Faz falta para criar modelos. Para ligar um modelo a um problema, não é a primeira parada.")],
  busca="“estágio IA”, “estágio automação”, “júnior automação”"),
 dict(id="preta", cor="#0F1418", tinta="#FFFFFF", nome="Linha Preta", quem="Já programo", ex="Backend, frontend, dados, QA…",
  tempo="De 3 a 4 meses, com 1 hora por dia", destino="Engenharia de IA", curto=["Engenharia", "de IA"],
  estacoes=[
   ("API na unha", ["API", "na unha"], "Chama o modelo direto, sem framework. Resposta em formato fixo, erro tratado e gasto anotado.", "sabe quanto custam mil pedidos."),
   (TESTE, None, "Nesta linha ele vem cedo. Escreve os casos antes de melhorar a instrução, como teste de software.", "muda a instrução e vê na hora o que quebrou."),
   ("IA que consulta", ["IA que", "consulta"], "Ela busca nos seus documentos antes de responder. Nas vagas, isso se chama RAG.", "toda resposta mostra de onde saiu, e ela sabe dizer “não achei”."),
   ("No ar, com gente", ["No ar,", "com gente"], "Registro do que acontece, limite de gasto e um jeito de chamar uma pessoa.", "ficou uma semana no ar e você sabe o que falhou."),
   ("Agente", ["Agente"], "Só agora. Uma IA que usa ferramentas em sequência, e que pede licença antes do que não tem volta.", "ele para sozinho quando deve parar."),
  ],
  chegada="Costuma ser a segunda vaga, não a primeira.",
  texto="Engenharia de IA liderou a lista de empregos em alta do LinkedIn em 2026. Quem entrou tinha, em média, 3,6 anos de experiência, e costumava vir de software ou de dados. Se você já programa, está na linha certa.",
  tabela=("O que eu perguntaria na entrevista", [("Qualidade", "Como você sabe que funciona?"), ("Custo", "Quanto sai cada resposta?"), ("Falha", "O que acontece quando ela erra?"), ("Escolha", "Por que IA, e não uma regra simples?")]),
  pula=[("Começar pelo LangChain", "Ele aparece nas vagas, então aprende. Mas depois da primeira estação, para saber o que ele faz por você."), ("Treinar um modelo do zero", "É outro trabalho, com outro orçamento. Usa um pronto e testa bem.")],
  busca="“engenheiro de IA”, “desenvolvedor LLM”, “RAG”"),
]
PAG = {l["id"]: 6 + 2 * i for i, l in enumerate(LINHAS)}   # página onde cada linha começa
P_TESTE, P_FECHADAS, P_ESTUDO, P_BILHETE, P_FONTES = 14, 15, 16, 17, 18

ONDAS = '<svg class="ondas" viewBox="0 0 48 32"><path d="M3 11C8 7.6 11 6 15 6C23 6 27 16 35 16C39 16 42 14.4 45 11"/><path d="M3 23C8 19.6 11 18 15 18C23 18 27 28 35 28C39 28 42 26.4 45 23"/></svg>'

def pag(n, cls, corpo, topo="", cor=""):
    est = f' style="{cor}"' if cor else ""
    return f'<section class="{cls}" id="p{n}"{est}><header><span>{topo}</span><a href="#p2" class="n">{n}</a></header>{corpo}</section>'

# ---------- mapa ----------
def mapa():
    X, MEIO = [46, 172, 298, 424], 455
    PONTO = [160, 223, 287, 350]          # onde cada linha entra na baldeação
    CIMA = [186, 246, 306]
    s = []
    texto = lambda x, y, ls, c="est", dy=17: "".join(f'<text class="{c}" x="{x}" y="{y + i*dy}">{l}</text>' for i, l in enumerate(ls))
    for l, x, m in zip(LINHAS, X, PONTO):
        d = abs(m - x) 
        s.append(f'<path d="M{x} 132V{MEIO-28-d}L{m} {MEIO-28}V{MEIO+28}L{x} {MEIO+28+d}V740" fill="none" stroke="{l["cor"]}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/>')
    for l, x in zip(LINHAS, X):
        i = next(k for k, e in enumerate(l["estacoes"]) if e[0] == TESTE)
        antes, depois = l["estacoes"][:i], l["estacoes"][i+1:]
        ys = CIMA[:len(antes)]
        yb = {1: [650], 3: [590, 642, 694]}[len(depois)]
        for (e, y) in list(zip(antes, ys)) + list(zip(depois, yb)):
            s.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#FBFAF6" stroke="#0F1418" stroke-width="4"/>')
            s.append(texto(x + 16, y + (5 if len(e[1]) == 1 else -4), e[1]))
        p = PAG[l["id"]]
        s.append(f'<a href="#p{p}"><rect x="{x-26}" y="92" width="116" height="52" rx="9" fill="{l["cor"]}"/>' + "".join(f'<text class="cab" x="{x-15}" y="{113+j*19}" fill="{l["tinta"]}">{t}</text>' for j, t in enumerate(QUEBRA[l["id"]])) + '</a>')
        s.append(f'<rect x="{x-26}" y="730" width="116" height="70" rx="9" fill="{l["cor"]}"/>' + "".join(f'<text class="cab" x="{x-15}" y="{(752 if len(l["curto"])==3 else 761)+j*19}" fill="{l["tinta"]}">{t}</text>' for j, t in enumerate(l["curto"])))
    s.append(f'<a href="#p{P_TESTE}"><rect x="130" y="{MEIO-27}" width="250" height="54" rx="27" fill="#FBFAF6" stroke="#0F1418" stroke-width="6"/><text class="teste" x="255" y="{MEIO+9}" text-anchor="middle">Teste de verdade</text></a>')
    s.append('<path d="M204 806V818H456V806M330 806V818" fill="none" stroke="#0F1418" stroke-width="3.5" stroke-dasharray="1 8" stroke-linecap="round"/><text class="nota" x="330" y="839" text-anchor="middle">com alguns anos de estrada, dá para trocar de linha</text>')
    return f'<svg class="mapa" viewBox="0 0 540 848">{"".join(s)}</svg>'

QUEBRA = {"laranja": ["Já tenho", "profissão"], "amarela": ["Vivo em", "planilha"], "azul": ["Começando", "do zero"], "preta": ["Já", "programo"]}

# ---------- páginas ----------
def olhos(x1, y1, r1, x2, y2, r2):
    o = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#0F1418" stroke-width="5"/><circle cx="{x+r*.3}" cy="{y+r*.25}" r="{r*.38}" fill="#0F1418"/>'
    return o(x1, y1, r1) + o(x2, y2, r2)

TREM = f'''<svg class="trem" viewBox="0 0 400 420"><g stroke="#0F1418" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">
<path d="M96 352L20 420M304 352L380 420M70 376H330M46 400H354" fill="none"/>
<path d="M60 330V110Q60 24 200 24Q340 24 340 110V330Q340 356 312 356H88Q60 356 60 330Z" fill="#FBFAF6"/>
<rect x="118" y="44" width="164" height="38" rx="9" fill="#0F1418"/><path d="M84 122Q84 98 108 98H292Q316 98 316 122V212H84Z" fill="#DDE3E2"/>
<path d="M60 262H340" stroke="#0F1418" stroke-width="22"/><circle cx="104" cy="308" r="17" fill="#F6C453"/><circle cx="296" cy="308" r="17" fill="#F6C453"/></g>
<text x="200" y="72" text-anchor="middle" fill="#F6C453" font-weight="800" font-size="25" letter-spacing="0">EMPREGO</text>
{olhos(160, 152, 34, 244, 148, 25)}<path d="M168 298Q196 322 238 296" fill="none" stroke="#0F1418" stroke-width="8" stroke-linecap="round"/></svg>'''

capa = f'<section class="laranja capa" id="p1"><div class="marca">{ONDAS}provavelmente</div><h1><span class="t c">Próxima</span><span class="t e">estação: IA</span></h1>{TREM}<div class="base"><b>Um mapa de carreira para o Brasil.</b><br>4 linhas, 1 baldeação e 6 estações fechadas.</div></section>'
p2 = f'<section class="papel p-mapa" id="p2">{mapa()}<div class="titulo-mapa"><b>Mapa da carreira em IA</b><span>{ONDAS}provavelmente</span></div></section>'
p3 = pag(3, "papel", '<h1>Onde você embarca?</h1><div class="tx"><p>A pergunta “o que eu estudo para trabalhar com IA?” não tem uma resposta só. Depende de onde você está hoje.</p></div><div class="portas">' + "".join(
    f'<a href="#p{PAG[l["id"]]}" style="background:{l["cor"]};color:{l["tinta"]}"><b>{l["quem"]}</b><span>{l["ex"]}</span><i>{PAG[l["id"]]}</i></a>' for l in LINHAS) + '</div><p class="frase">Caiu em duas? Pega a que usa mais do que você já sabe.</p>')
fichas = "".join(f'<i class="{"cria" if k == 7 else ""}">{"cria" if k == 7 else "usa"}</i>' for k in range(8))
p4 = pag(4, "preto", f'<h1>A vaga de IA mais comum não é criar IA</h1><div class="fichas">{fichas}</div><div class="tx"><p>Em 2025, 182 mil anúncios de emprego no Brasil pediam alguma habilidade de IA. No ano anterior, eram 63 mil.</p><p>De cada oito, <b>sete são de gente que usa IA</b> no marketing, no financeiro, no atendimento. Uma é de quem constrói.</p><p>E calma: isso ainda é menos de 4 em cada 100 anúncios. Cresce rápido, mas não é todo o mercado.</p></div><p class="frase">Antes de estudar, escolhe se você quer usar ou construir. O caminho muda inteiro.</p>')
p5 = pag(5, "amarelo", '''<h1>Cuidado com o vão</h1><div class="tx"><p>Entre o salário da manchete e o do primeiro emprego existe um buraco.</p></div>
<div class="vao"><div><span>Engenharia de IA, começo da faixa</span><i style="width:100%"></i><b>R$ 20.300</b></div><div><span>58% dos juniores em dados ganham até</span><i class="l" style="width:19.7%"></i><b>R$ 4.000</b></div></div>
<div class="tx"><p>O primeiro número vem das contratações de uma consultoria. O segundo, de uma pesquisa com quem trabalha na área. Os dois são reais. São pessoas em momentos diferentes.</p><p>E o júnior é quem mais trabalha presencial: 36,6% vão todo dia. Se a única vaga que você aceita é remota, a fila é maior.</p></div>
<p class="frase">Quem promete R$ 20 mil no primeiro emprego provavelmente está vendendo curso.</p>''')

def linha(l):
    n = PAG[l["id"]]
    var = f'--l:{l["cor"]};--t:{l["tinta"]}'
    itens = "".join(f'<li class="{"bald" if e[0] == TESTE else ""}"><h2>{"Teste de verdade" if e[0] == TESTE else e[0]}{f"""<a href="#p{P_TESTE}">baldeação: página {P_TESTE}</a>""" if e[0] == TESTE else ""}</h2><p>{e[2]}</p><p class="desce"><b>Desce quando</b> {e[3]}</p></li>' for e in l["estacoes"])
    a = pag(n, "papel linha", f'<div class="placa"><b>{l["quem"]}</b><span>{l["tempo"]}</span></div><ol class="trilho">{itens}</ol>', l["nome"], var)
    tit, lin = l["tabela"]
    b = pag(n + 1, "papel linha", f'<div class="destino"><small>Destino: {l["destino"]}</small><h1>{l["chegada"]}</h1></div><div class="tx menor"><p>{l["texto"]}</p></div><div class="tabela"><h2>{tit}</h2>' + "".join(f'<div><b>{x}</b><span>{y}</span></div>' for x, y in lin) + '</div><div class="pula"><h2>Passa direto por</h2>' + "".join(f'<p><b>{x}.</b> {y}</p>' for x, y in l["pula"]) + f'</div><p class="busca"><b>Procura vaga por:</b> {l["busca"]}</p>', l["nome"], var)
    return a + b

quad = "".join(f'<i class="{"x" if k in (6, 13, 14, 22, 27, 31, 38, 44, 45) else ""}"></i>' for k in range(50))
p14 = pag(P_TESTE, "laranja", f'''<h1>A baldeação: teste de verdade</h1><div class="tx"><p>As quatro linhas passam aqui, porque é a parte mais fácil de pular. Fazer a IA acertar uma vez é fácil. Saber <b>quantas vezes ela erra</b> é o que você leva para a entrevista.</p></div>
<div class="quad">{quad}</div><ol class="passos"><li>Junta casos com a resposta certa do lado. Metade deles, difíceis.</li><li>Roda tudo e conta os erros.</li><li>Agrupa: é data? É gíria? É coisa que faltou?</li><li>Muda uma coisa só. Roda os mesmos casos de novo.</li></ol>
<div class="cv"><s>Conhecimento em inteligência artificial</s><b>“Testei com 50 casos. Acertava 41, os erros eram de data, corrigi e fui para 47.”</b></div><p class="mini">Os números do exemplo são inventados. Os seus precisam ser de verdade.</p>''')
FECHADAS = [("Curso caro de prompt", "O bom pedido depende do seu trabalho, e isso você já conhece.", "o professor mostrar onde a IA errou, na sua área."), ("Colecionar certificado", "Ele diz que você assistiu. Não diz que você faz.", "a vaga que você quer pedir aquele certificado."), ("Matemática antes de tudo", "É fácil desistir aqui sem ter feito nada funcionar.", "você quiser criar modelos, e não só usar."), ("A ferramenta da moda", "Ela muda. O que está por baixo muda bem menos.", "ela aparecer em várias vagas que você quer."), ("Cem currículos iguais", "Cinco por semana, ajustados para a vaga, rendem conversa melhor.", None), ("Esperar ficar pronto", "Ninguém avisa quando você ficou.", None)]
p15 = pag(P_FECHADAS, "preto", '<h1>Estações fechadas</h1><div class="tx"><p>O trem passa por elas sem parar. Isto é opinião minha, não pesquisa.</p></div><ul class="fechadas">' + "".join(f'<li><b>{a}</b><p>{b}</p><small>{"Reabre quando " + c if c else "Sem previsão de reabertura."}</small></li>' for a, b, c in FECHADAS) + '</ul>')
ESTUDO = [("Python", "Curso em Vídeo, Python Mundo 1", "Português, 40 horas. Só o certificado é pago.", "https://www.cursoemvideo.com/curso/python-3-mundo-1/", "azul amarela"), ("SQL", "Curso em Vídeo, MySQL", "Português, 40 horas. Só o certificado é pago.", "https://www.cursoemvideo.com/curso/mysql/", "amarela"), ("Power BI", "Microsoft Learn, Introdução ao Power BI", "Português.", "https://learn.microsoft.com/pt-br/training/paths/get-started-power-bi/", "amarela"), ("Automação", "n8n, Essentials", "Inglês, de 2 a 4 horas.", "https://learn.n8n.io/courses/course-v1:n8n+N8N101+2026H2/about", "laranja azul"), ("Apps com IA", "Microsoft, IA generativa para iniciantes", "Português, 21 lições.", "https://github.com/microsoft/generative-ai-for-beginners/blob/main/translations/pt-BR/README.md", "azul preta"), ("Agentes", "Hugging Face, Agents Course", "Inglês ou espanhol. Pede Python básico.", "https://huggingface.co/learn/agents-course/unit0/introduction", "preta"), ("Por dentro dos modelos", "Google, Curso intensivo de machine learning", "Português. Para quando bater a curiosidade.", "https://developers.google.com/machine-learning/crash-course?hl=pt-br", "preta")]
COR = {l["id"]: l["cor"] for l in LINHAS}
p16 = pag(P_ESTUDO, "papel", '<h1>Onde estudar sem pagar</h1><div class="tx"><p>Um curso por assunto. Toca no nome para abrir. A bolinha mostra a linha.</p></div><div class="estudo">' + "".join(f'<a href="{u}"><span class="bol">{"".join(f"""<i style="background:{COR[c]}"></i>""" for c in ls.split())}</span><small>{t}</small><b>{n}</b><span>{d}</span></a>' for t, n, d, u, ls in ESTUDO) + '</div>')
p17 = pag(P_BILHETE, "laranja", f'''<h1>Agora preenche o bilhete</h1><div class="tx"><p>Tira print, escreve por cima e manda para alguém que vai te cobrar.</p></div>
<div class="bilhete"><div class="cabo">{ONDAS}<b>Só ida</b></div><div><small>Minha linha</small><div class="cores">{"".join(f'<i style="background:{l["cor"]}"></i>' for l in LINHAS)}</div></div><div><small>A estação em que eu estou</small><u></u></div><div><small>O que eu vou ter para mostrar</small><u></u><u></u></div><div class="dois"><div><small>Até o dia</small><u></u></div><div><small>Quem vai me cobrar</small><u></u></div></div></div>
<p class="frase">Marca só a próxima estação. O resto da linha não vai sair do lugar.</p>''')
F = lambda t, u: f'<a href="{u}">{t}</a>'
PWC = "https://www.pwc.com.br/pt/estudos/servicos/consultoria-negocios/2026/barometro-empregos-ia-2026.pdf"
BAIN = "https://www.bain.com/contentassets/aaff7ea7a43944dbac97232329c3c1b6/baincompany-e-data-hackers_state-of-data-2025-2026.pdf"
p18 = pag(P_FONTES, "papel", f'''<h1>De onde saiu cada número</h1><div class="tx fatos">
<p><b>182 mil anúncios, sete em cada oito para usar IA, 3,6% do total.</b> Anúncios de 2025. {F("PwC Brasil, 2026", PWC)}</p>
<p><b>58% dos juniores até R$ 4 mil, 36,6% presenciais, 54% sem experiência em TI, 58% com pós.</b> 3.200 respostas entre outubro e dezembro de 2025. Responde quem quer, então não é um retrato exato do país. {F("Data Hackers e Bain", BAIN)}</p>
<p><b>R$ 20.300 e o cargo mais procurado.</b> Salário-base mensal das contratações feitas pela própria consultoria. A faixa vai até R$ 28.200. {F("Robert Half, Guia 2027", "https://www.roberthalf.com/br/pt/sobre-robert-half/imprensa/guiasalarial2027roberthalf")}</p>
<p><b>3,6 anos de experiência.</b> Média antes de chegar ao cargo. {F("Lista do LinkedIn, na Forbes", "https://forbes.com.br/carreira/2026/01/empregos-em-alta-para-2026-linkedin-lista-as-profissoes-que-mais-crescem-no-brasil/")}</p>
<p><b>As onze vagas.</b> Anúncios de estágio e júnior que eu abri e li em dezembro de 2026. Não representam o mercado.</p>
<p><b>O que é opinião:</b> a ordem das estações, os prazos, o que pular e as perguntas de entrevista.</p></div>
<p class="frase">Emprego eu não posso te prometer. O caminho, eu consigo te mostrar.</p><p class="mini">Feito em dezembro de 2026. Achou um erro? contato@provavelmente.com</p>''')

CSS = '''@font-face{font-family:B;src:url(../docs/letra.woff2);font-weight:400 800}@page{size:135mm 212mm;margin:0}*{box-sizing:border-box;margin:0}
html{print-color-adjust:exact;-webkit-print-color-adjust:exact}a{color:inherit}ol,ul{list-style:none;padding:0}
section{width:135mm;height:212mm;position:relative;overflow:hidden;break-after:page;padding:8mm 10mm 9mm;font:500 14pt/1.36 B;color:#0F1418;display:flex;flex-direction:column;background-image:linear-gradient(var(--g) .25mm,transparent .25mm),linear-gradient(90deg,var(--g) .25mm,transparent .25mm);background-size:9mm 9mm}
section:last-child{break-after:auto}
.laranja{background-color:#E0793A;--g:#ffffff2e}.papel{background-color:#F1EFE9;--g:#0f14180f}.preto{background-color:#0F1418;color:#fff;--g:#ffffff0d}.amarelo{background-color:#F6C453;--g:#ffffff3d}
header{display:flex;justify-content:space-between;align-items:flex-start;font-weight:800;font-size:15pt;line-height:1;letter-spacing:-.02em;margin-bottom:4mm;min-height:7mm}.n{text-decoration:none;font-size:20pt}
h1{font-weight:800;font-size:31pt;line-height:1;letter-spacing:-.04em;margin-bottom:5mm;text-wrap:balance}h2{font-weight:800;font-size:14pt;line-height:1.1;letter-spacing:-.02em}
.tx{display:grid;gap:3.5mm}.menor{font-size:12.5pt;line-height:1.32}.mini{font-size:10.5pt;line-height:1.3;margin-top:3mm}small{font-size:10.5pt;line-height:1.25}
.frase{font-weight:800;font-size:18pt;line-height:1.12;letter-spacing:-.025em;margin-top:auto;padding-top:4mm;text-wrap:pretty}.preto .frase{color:#F3A775}
.capa h1{margin:11mm 0 0}.t{display:block;width:max-content;font-size:54pt;line-height:1;padding:.02em .16em .12em;border-radius:.08em}.c{background:#FBFAF6;transform:rotate(-3deg)}.e{background:#0F1418;color:#FBFAF6;transform:rotate(2deg)}
.marca{display:flex;align-items:center;gap:2.5mm;font-weight:800;font-size:15pt;letter-spacing:-.03em}.ondas{width:9mm;fill:none;stroke:currentColor;stroke-width:5;stroke-linecap:round}
.trem{position:absolute;width:112mm;left:14mm;bottom:-1mm;font-family:B}.base{position:absolute;left:10mm;bottom:9mm;background:#FBFAF6;padding:3mm 4mm;border-radius:2mm;font-size:14pt;line-height:1.25}
.p-mapa{padding:0}.mapa{position:absolute;inset:0;width:100%;height:100%;font-family:B}.est{font-weight:800;font-size:15px;letter-spacing:-.02em}.cab{font-weight:800;font-size:18px;letter-spacing:-.025em}.teste{font-weight:800;font-size:27px;letter-spacing:-.03em}.nota{font-weight:500;font-size:14.5px}
.titulo-mapa{position:absolute;left:6mm;right:6mm;top:6.5mm;display:flex;justify-content:space-between;align-items:center;font-weight:800;letter-spacing:-.035em}.titulo-mapa b{font-size:22pt;line-height:1}.titulo-mapa span{display:flex;align-items:center;gap:1.5mm;font-size:11pt}.titulo-mapa .ondas{width:6.5mm;stroke:#E0793A}
.portas{display:grid;gap:3.5mm;margin-top:7mm}.portas a{display:grid;grid-template-columns:1fr auto;align-items:center;text-decoration:none;border-radius:3.5mm;padding:4mm 5mm 4.5mm}.portas b{font-size:19pt;line-height:1.1;letter-spacing:-.03em}.portas span{font-size:12pt;grid-row:2}.portas i{font-style:normal;font-weight:800;font-size:22pt;grid-row:1/3;grid-column:2}
.fichas{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin:2mm 0 8mm}.fichas i{font-style:normal;font-weight:800;font-size:17pt;line-height:1;height:22mm;border-radius:2.5mm;background:#FBFAF6;color:#0F1418;display:flex;align-items:flex-end;padding:3mm}.fichas .cria{background:#E0793A;transform:rotate(5deg)}
.vao{display:grid;gap:5mm;margin:6mm 0 7mm}.vao div{display:grid;gap:1.2mm}.vao span{font-size:12pt;line-height:1.2}.vao i{height:14mm;background:#0F1418}.vao .l{background:#C2561B}.vao b{font-size:24pt;line-height:1;letter-spacing:-.03em}
.placa{background:var(--l);color:var(--t);border-radius:3.5mm;padding:3.5mm 5mm 4mm;display:grid;gap:1mm;margin-bottom:4mm}.placa b{font-size:24pt;line-height:1;letter-spacing:-.035em}.placa span{font-size:12pt;line-height:1.2}
.trilho{position:relative;flex:1;display:flex;flex-direction:column;justify-content:space-between;padding-left:12mm}.trilho:before{content:"";position:absolute;left:2.6mm;top:-6mm;bottom:-10mm;width:3.8mm;background:var(--l)}
.trilho li{position:relative;font-size:11.6pt;line-height:1.25;text-wrap:pretty}.linha{padding-bottom:7mm;padding-top:7mm}.linha header{margin-bottom:2.5mm}.trilho li:before{content:"";position:absolute;left:-10.8mm;top:.2mm;width:6mm;height:6mm;border-radius:50%;background:#FBFAF6;border:1.1mm solid #0F1418}.trilho h2{margin-bottom:.6mm;font-size:14.5pt}.trilho h2 a{font-size:10.5pt;margin-left:3mm;letter-spacing:0}
.desce{margin-top:.8mm}.desce b{background:var(--l);color:var(--t);padding:.1mm 1.6mm .5mm;border-radius:1mm;margin-right:.6mm}.bald{background:#FBFAF6;border-radius:3mm;padding:2mm 3.5mm 2.4mm;margin-left:-1mm}.trilho .bald:before{left:-11.3mm;top:2mm;width:9mm;height:9mm;border-width:1.6mm}
.destino small{display:inline-block;background:var(--l);color:var(--t);font-weight:800;font-size:12pt;padding:1mm 3mm 1.5mm;border-radius:1.5mm;margin-bottom:4mm}.destino h1{font-size:27pt;margin-bottom:4mm}
.tabela{background:#FBFAF6;border-radius:3mm;padding:4mm 5mm;margin-top:5mm;font-size:11.8pt;line-height:1.24}.tabela h2,.pula h2{margin-bottom:2mm}.tabela div{display:grid;grid-template-columns:29mm 1fr;gap:3mm;padding:1.7mm 0;border-top:.3mm solid #0f141833}
.pula{margin-top:5mm;display:grid;gap:2mm;font-size:11.8pt;line-height:1.28}.pula p{padding-left:7mm;position:relative}.pula p:before,.fechadas li:before{content:"";position:absolute;left:0;top:.6mm;width:4mm;height:4mm;background:linear-gradient(45deg,transparent 40%,#C2561B 40% 60%,transparent 60%),linear-gradient(-45deg,transparent 40%,#C2561B 40% 60%,transparent 60%)}.busca{margin-top:auto;padding-top:3mm;font-size:12pt;line-height:1.28}
.quad{display:grid;grid-template-columns:repeat(10,1fr);gap:1.3mm;margin:5mm 0}.quad i{height:5.6mm;background:#0F1418;border-radius:.8mm}.quad .x{background:#FBFAF6}
.passos{counter-reset:q;display:grid;gap:2.4mm;font-size:13pt;line-height:1.25}.passos li{counter-increment:q;padding-left:8mm;position:relative}.passos li:before{content:counter(q);position:absolute;left:0;font-weight:800;font-size:16pt;line-height:1.05}
.cv{background:#FBFAF6;border-radius:3mm;padding:4mm 5mm;display:grid;gap:2mm;margin-top:auto}.cv s{font-size:12pt}.cv b{font-size:15.5pt;line-height:1.15;letter-spacing:-.02em}
.fechadas{display:flex;flex-direction:column;justify-content:space-between;flex:1;margin-top:6mm}.fechadas li{position:relative;padding-left:9mm;font-size:12pt;line-height:1.28}.fechadas li:before{width:5.4mm;height:5.4mm;top:.2mm}.fechadas b{font-size:16pt;line-height:1.1;letter-spacing:-.02em}.fechadas small{color:#F3A775;font-size:11.5pt}
.preto .fechadas li:before{filter:brightness(1.35)}
.estudo{display:grid;gap:2mm;margin-top:4mm}.estudo a{background:#FBFAF6;border-radius:2.5mm;padding:1.7mm 4mm 2.1mm;text-decoration:none;display:grid;position:relative;font-size:10.5pt;line-height:1.25}.estudo b{font-size:13pt;line-height:1.15;letter-spacing:-.02em;text-decoration:underline;text-underline-offset:.7mm;text-decoration-thickness:.3mm}.estudo small{font-weight:800;color:#A84610}.bol{position:absolute;right:4mm;top:2.8mm;display:flex;gap:1.2mm}.bol i{width:4mm;height:4mm;border-radius:50%}
.bilhete{background:#FBFAF6;border-radius:4mm;padding:6mm;margin:5mm 0;display:grid;gap:4.6mm;transform:rotate(-1.5deg);-webkit-mask:radial-gradient(circle 4mm at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 4mm at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat}.bilhete u{display:block;border-bottom:.5mm solid #0F1418;height:9mm}.bilhete small{font-weight:800;font-size:12pt}.cabo{display:flex;justify-content:space-between;align-items:center}.cabo b{font-size:24pt;line-height:1;letter-spacing:-.03em}.cabo .ondas{stroke:#E0793A;width:12mm}.cores{display:flex;gap:4mm;margin-top:2mm}.cores i{width:11mm;height:11mm;border-radius:50%}.dois{display:grid;grid-template-columns:30mm 1fr;gap:5mm}
.fatos{font-size:11.8pt;line-height:1.33;gap:3mm}'''
html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Próxima estação: IA</title><style>{CSS}</style></head><body>{capa}{p2}{p3}{p4}{p5}{"".join(map(linha, LINHAS))}{p14}{p15}{p16}{p17}{p18}</body></html>'
(AQUI / "roadmap.html").write_text(html, encoding="utf-8")
subprocess.run(["google-chrome", "--headless", "--no-pdf-header-footer", f"--print-to-pdf={PDF}", (AQUI / "roadmap.html").as_uri()], check=True, capture_output=True)
print(PDF.name, PDF.stat().st_size // 1024, "KB")
