{
  const { etapas } = JSON.parse(document.getElementById('dados-guia').textContent)
  const caixa = document.getElementById('comeco')
  const cria = (tag, props = {}, ...filhos) => {
    const el = Object.assign(document.createElement(tag), props)
    el.append(...filhos)
    return el
  }

  const TOTAL = etapas.length
  let feitasTeste = []   // resultado por etapa: acertos de 0 a 2
  let respondidas = 0, certas = 0

  const mostra = (...itens) => {
    const primeira = !caixa.dataset.pronta
    caixa.dataset.pronta = 1
    caixa.replaceChildren(...itens)
    if (primeira) return
    const titulo = caixa.querySelector('h2')
    titulo.tabIndex = -1
    titulo.focus({ preventScroll: true })
    const alto = caixa.getBoundingClientRect().top
    if (alto < 0 || alto > innerHeight * .6) caixa.scrollIntoView({ block: 'start' })
  }
  const botao = (texto, acao, classe = '') => cria('button', { type: 'button', textContent: texto, className: classe, onclick: acao })
  const link = (texto, url) => cria('a', { href: url, className: 'botao', target: '_blank', rel: 'noopener', textContent: texto })
  const embaralha = lista => lista.map(x => [Math.random(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1])

  const inicio = () => {
    feitasTeste = []; respondidas = certas = 0
    document.querySelectorAll('.etapas .sua').forEach(d => d.classList.remove('sua'))
    mostra(
      cria('h2', { textContent: 'Você já escreveu código?' }),
      cria('div', { className: 'opcoes' },
        botao('Nunca', () => resultado(0)),
        botao('Um pouco, ou trabalho com isso', () => questao(0, 0)),
        botao('Não quero programar', semCodigo)),
      cria('p', { className: 'prazo', textContent: 'Quem já programa faz um teste de 2 a 14 perguntas. Ele para quando acha o seu ponto de partida.' })
    )
  }

  // Duas perguntas por etapa. O teste para na primeira etapa zerada ou na segunda pela metade.
  const questao = (e, q) => {
    const { p, codigo, opcoes, porque } = etapas[e].teste[q]
    if (!q) feitasTeste[e] = 0
    const barra = cria('div', { className: 'andamento' }, ...etapas.map((_, i) => cria('i', { className: i < e ? 'foi' : i === e ? 'agora' : '' })))
    barra.setAttribute('aria-hidden', 'true')
    const lista = cria('div', { className: 'opcoes' })
    const responde = (escolha, alvo) => {
      const acertou = escolha === opcoes[0]
      respondidas++
      if (acertou) { certas++; feitasTeste[e]++ }
      for (const b of lista.children) {
        b.disabled = true
        if (b.textContent === opcoes[0]) b.className = 'certa'
        else if (b === alvo && escolha) b.className = 'errada'
      }
      const continua = botao('Continuar', () => {
        if (q === 0) return questao(e, 1)
        const metade = feitasTeste.filter(n => n === 1).length
        if (feitasTeste[e] === 0 || metade > 1 || e === TOTAL - 1) {
          const comeco = feitasTeste.findIndex(n => n < 2)
          return resultado(comeco < 0 ? TOTAL : comeco)
        }
        questao(e + 1, 0)
      }, 'botao')
      const aviso = cria('div', { className: 'porque' }, cria('p', {}, cria('b', { textContent: acertou ? 'Certo. ' : escolha ? 'Não é essa. ' : 'Tudo bem. ' }), porque), continua)
      aviso.setAttribute('role', 'status')
      caixa.append(aviso)
      continua.focus({ preventScroll: true })
      aviso.scrollIntoView({ block: 'nearest' })
    }
    lista.append(...embaralha(opcoes).map(o => botao(o, ev => responde(o, ev.currentTarget))), botao('Não sei', ev => responde('', ev.currentTarget)))
    mostra(
      barra, cria('p', { className: 'onde', textContent: `Etapa ${e + 1} de ${TOTAL}, pergunta ${q + 1} de 2` }),
      cria('h2', { textContent: p }),
      ...(codigo ? [cria('pre', { textContent: codigo })] : []), lista
    )
  }

  const plural = n => `${n} ${n === 1 ? 'semana' : 'semanas'}`
  const resultado = comeco => {
    const passou = comeco === TOTAL
    const e = etapas[passou ? TOTAL - 1 : comeco]
    const testou = feitasTeste.length > 0
    const situacao = i => !testou ? (i === comeco ? 'comece aqui' : '') : i >= feitasTeste.length ? 'ainda não testada' : ['para estudar', 'para revisar', 'você já sabe'][feitasTeste[i]]
    const mapa = cria('ol', { className: 'mapa' }, ...etapas.map((x, i) => cria('li', { className: i === comeco ? 'aqui' : feitasTeste[i] === 2 ? 'sabe' : '' },
      cria('b', { textContent: i + 1 }), cria('span', { textContent: x.nome }), cria('small', { textContent: situacao(i) }))))
    // Etapa já dominada não entra na conta, e etapa para revisar conta pela metade.
    const horasFaltando = etapas.reduce((s, x, i) => s + x.horas * (feitasTeste[i] === 2 ? 0 : feitasTeste[i] === 1 ? .5 : 1), 0)
    const prazo = cria('p', { className: 'prazo' })
    prazo.setAttribute('role', 'status')
    const ritmos = [3, 5, 10].map(h => botao(`${h} h`, () => calcula(h)))
    const calcula = h => {
      ritmos.forEach((b, i) => b.setAttribute('aria-pressed', [3, 5, 10][i] === h))
      const desta = e.horas * (feitasTeste[comeco] === 1 ? .5 : 1)
      prazo.textContent = `Esta etapa leva cerca de ${plural(Math.ceil(desta / h))}. O que falta do caminho inteiro, cerca de ${plural(Math.ceil(horasFaltando / h))}. É uma estimativa.`
    }
    calcula(5)
    mostra(...[
      cria('p', { className: 'onde', textContent: passou ? 'Você passou pelas sete etapas' : `Comece na etapa ${comeco + 1} de ${TOTAL}` }),
      cria('h2', { textContent: passou ? 'Hora de colocar um projeto no ar' : e.nome }),
      testou && cria('p', { textContent: `Você acertou ${certas} de ${respondidas}. O teste é curto, então use como ponto de partida, não como nota.` }),
      cria('h3', { textContent: 'Faça isto primeiro' }), cria('p', { textContent: passou ? 'Publique o projeto de que você mais gostou e deixe pessoas de fora usarem por duas semanas. Depois conte o que falhou e o que você mudou.' : e.tarefa }),
      !passou && cria('p', {}, cria('b', { textContent: 'Deu certo quando: ' }), e.certo[0].toLowerCase() + e.certo.slice(1)),
      !passou && cria('p', { className: 'sobre', textContent: `${e.fonte}. ${e.sobre}` }),
      !passou && link('Abrir o material grátis', e.url),
      !passou && cria('h3', { textContent: 'Quanto tempo você tem por semana?' }),
      !passou && cria('div', { className: 'ritmo' }, ...ritmos), !passou && prazo,
      cria('h3', { textContent: 'O seu mapa' }), mapa,
      document.getElementById('receber') && cria('a', { href: '#receber', className: 'botao', textContent: 'Receber o guia completo' }),
      botao(testou ? 'Fazer o teste de novo' : 'Mudar a resposta', inicio, 'volta')
    ].filter(Boolean))
    document.querySelectorAll('.etapas details').forEach((d, i) => d.classList.toggle('sua', i === comeco))
  }
  const semCodigo = () => mostra(
    cria('p', { className: 'onde', textContent: 'Você não precisa programar' }),
    cria('h2', { textContent: 'Comece por automação' }),
    cria('h3', { textContent: 'Faça isto primeiro' }),
    cria('p', { textContent: 'Escolha uma tarefa chata que você repete toda semana, como copiar dados de um e-mail para uma planilha. Tente automatizar só ela.' }),
    cria('p', { className: 'sobre', textContent: 'n8n Essentials. Curso em inglês, grátis, sobre uma ferramenta de arrastar e ligar blocos.' }),
    link('Abrir o material grátis', 'https://learn.n8n.io/courses/course-v1:n8n+N8N101+2026H2/about'),
    cria('p', { className: 'prazo', textContent: 'O guia em PDF é para quem quer programar. Ainda não fiz o de automação.' }),
    botao('Mudar a resposta', inicio, 'volta')
  )
  inicio()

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
