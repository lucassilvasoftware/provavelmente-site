{
  const { etapas } = JSON.parse(document.getElementById('dados-guia').textContent)
  const caixa = document.getElementById('comeco')
  const cria = (tag, props = {}, ...filhos) => {
    const el = Object.assign(document.createElement(tag), props)
    el.append(...filhos)
    return el
  }

  // Cada resposta leva à próxima pergunta ou à etapa (número). Zero é para quem não quer programar.
  const perguntas = {
    codigo: ['Você já escreveu código?', [['Nunca', 1], ['Um pouco', 'sozinho'], ['Trabalho com isso', 'ia'], ['Não quero programar', 0]]],
    sozinho: ['Você consegue ler um arquivo, mudar os dados e salvar outro, sem copiar pronto?', [['Consigo', 'ia'], ['Ainda não', 1], ['Não entendi a pergunta', 1]]],
    ia: ['Você já colocou IA dentro de um programa seu?', [['Ainda não', 2], ['Já, uma chamada simples', 3], ['Já, com documentos ou agentes', 5]]],
    tempo: ['Quanto tempo você tem por semana?', [['Umas 3 horas', 3], ['Umas 5 horas', 5], ['10 horas ou mais', 10]]]
  }
  const passos = []   // perguntas já respondidas, para o botão Voltar
  let etapa = null

  const mostra = (...itens) => {
    caixa.replaceChildren(...itens)
    const titulo = caixa.querySelector('h2')
    titulo.tabIndex = -1
    if (passos.length) {
      titulo.focus({ preventScroll: true })
      const alto = caixa.getBoundingClientRect().top
      if (alto < 0 || alto > innerHeight * .6) caixa.scrollIntoView({ block: 'start' })
    }
  }
  const volta = () => {
    const anterior = passos.pop()
    pergunta(anterior)
  }
  const botaoVolta = texto => cria('button', { type: 'button', className: 'volta', textContent: texto, onclick: volta })

  const pergunta = nome => {
    const [texto, opcoes] = perguntas[nome]
    const lista = cria('div', { className: 'opcoes' }, ...opcoes.map(([rotulo, destino]) => cria('button', {
      type: 'button', textContent: rotulo, onclick: () => {
        passos.push(nome)
        if (nome === 'tempo') return resultado(destino)
        if (typeof destino === 'string') return pergunta(destino)
        etapa = destino
        etapa ? pergunta('tempo') : semCodigo()
      }
    })))
    mostra(cria('h2', { textContent: texto }), lista, ...(passos.length ? [botaoVolta('Voltar')] : []))
  }

  const link = (texto, url) => cria('a', { href: url, className: 'botao', target: '_blank', rel: 'noopener', textContent: texto })
  const resultado = horas => {
    const e = etapas[etapa - 1]
    const semanas = Math.ceil(e.horas / horas)
    mostra(
      cria('p', { className: 'onde', textContent: `Comece na etapa ${etapa} de ${etapas.length}` }),
      cria('h2', { textContent: e.nome }),
      cria('h3', { textContent: 'Faça isto primeiro' }), cria('p', { textContent: e.tarefa }),
      cria('p', {}, cria('b', { textContent: 'Deu certo quando: ' }), e.certo[0].toLowerCase() + e.certo.slice(1)),
      cria('p', { className: 'sobre', textContent: `${e.fonte}. ${e.sobre}` }),
      link('Abrir o material grátis', e.url),
      cria('p', { className: 'prazo', textContent: `No seu ritmo, esta etapa leva cerca de ${semanas} ${semanas === 1 ? 'semana' : 'semanas'}. É uma estimativa.` }),
      botaoVolta('Mudar a resposta')
    )
    document.querySelectorAll('.etapas details').forEach((d, i) => d.classList.toggle('sua', i === etapa - 1))
  }
  const semCodigo = () => mostra(
    cria('p', { className: 'onde', textContent: 'Você não precisa programar' }),
    cria('h2', { textContent: 'Comece por automação' }),
    cria('h3', { textContent: 'Faça isto primeiro' }),
    cria('p', { textContent: 'Escolha uma tarefa chata que você repete toda semana, como copiar dados de um e-mail para uma planilha. Tente automatizar só ela.' }),
    cria('p', { className: 'sobre', textContent: 'n8n Essentials. Curso em inglês, grátis, sobre uma ferramenta de arrastar e ligar blocos.' }),
    link('Abrir o material grátis', 'https://learn.n8n.io/courses/course-v1:n8n+N8N101+2026H2/about'),
    cria('p', { className: 'prazo', textContent: 'O guia em PDF é para quem quer programar. Ainda não fiz o de automação.' }),
    botaoVolta('Mudar a resposta')
  )
  pergunta('codigo')

  // O que a pessoa já sabe fica guardado só no navegador dela.
  const chave = 'etapas-feitas'
  let feitas = []
  try { feitas = JSON.parse(localStorage.getItem(chave)) || [] } catch {}
  const marcas = [...document.querySelectorAll('.etapas input')]
  const conta = document.getElementById('conta')
  const atualiza = () => {
    const n = marcas.filter(m => m.checked).length
    conta.textContent = n ? `Você marcou ${n} de ${marcas.length}. Fica salvo neste aparelho.` : 'Toque numa etapa para ver o que fazer. Marque as que você já domina.'
    marcas.forEach(m => m.closest('details').classList.toggle('feita', m.checked))
  }
  marcas.forEach((m, i) => {
    m.checked = feitas.includes(i)
    m.closest('label').hidden = false
    m.onchange = () => {
      atualiza()
      try { localStorage.setItem(chave, JSON.stringify(marcas.flatMap((x, j) => x.checked ? [j] : []))) } catch {}
    }
  })
  atualiza()
}
