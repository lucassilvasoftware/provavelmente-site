{
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches
  // Os olhos seguem o mouse ou o dedo.
  const olhos = [...document.querySelectorAll('.olho')]
  const cara = document.querySelector('.cara')
  const olha = (x, y) => {
    const b = cara.getBoundingClientRect()
    const dx = x - (b.left + b.width / 2), dy = y - (b.top + b.height / 2), n = Math.hypot(dx, dy) || 1
    for (const o of olhos) {
      const r = +o.dataset.r * Math.min(1, n / 120)
      o.setAttribute('cx', +o.dataset.x + dx / n * r)
      o.setAttribute('cy', +o.dataset.y + dy / n * r)
    }
  }
  if (!calmo) for (const t of ['pointermove', 'pointerdown']) addEventListener(t, e => olha(e.clientX, e.clientY), { passive: true })

  const perguntas = [
    ['A IA tem certeza do que está falando?', 91, 9, 0],
    ['Ela inventou essa fonte?', 74, 19, 7],
    ['Meu chefe escreveu esse e-mail com IA?', 96, 4, 0],
    ['Dá pra confiar na conta de cabeça dela?', 38, 5, 57],
    ['Você vai ler os termos de uso?', 2, 0, 98],
    ['Esse site foi feito com ajuda de IA?', 1, 99, 0]
  ]
  let n = 0
  const linhas = [...document.querySelectorAll('.barra')]
  document.getElementById('outra')?.addEventListener('click', () => {
    n = (n + 1) % perguntas.length
    const [p, ...v] = perguntas[n]
    document.getElementById('pergunta').textContent = p
    const maior = Math.max(...v)
    linhas.forEach((l, i) => {
      l.children[1].style.setProperty('--p', v[i])
      l.children[2].textContent = v[i] + '%'
      l.classList.toggle('ganhou', v[i] === maior)
    })
  })
}
