// Clicar no e-mail de contato copia o endereço. Sem acesso à área de transferência, abre o programa de e-mail.
const aviso = document.createElement('p')
aviso.className = 'so-leitor'
aviso.setAttribute('role', 'status')
document.body.append(aviso)
const semMovimento = matchMedia('(prefers-reduced-motion: reduce)')
for (const a of document.querySelectorAll('[data-copia]')) {
  // os dois textos ocupam o mesmo lugar, então nada muda de tamanho quando um troca pelo outro
  const alvo = a.querySelector('span') || a
  const rolo = document.createElement('span')
  rolo.className = 'rolo'
  rolo.innerHTML = '<span></span><span aria-hidden="true"><svg viewBox="0 0 20 20"><path pathLength="1" d="M3 11l5 5L17 5"/></svg>Copiado!</span>'
  rolo.firstChild.textContent = alvo.textContent
  alvo.replaceChildren(rolo)
  let volta
  a.addEventListener('click', async ev => {
    if (ev.ctrlKey || ev.metaKey || ev.shiftKey) return
    ev.preventDefault()
    try { await navigator.clipboard.writeText(a.dataset.copia) } catch { location.href = a.href; return }
    if (!semMovimento.matches) a.animate({ scale: [1, .96, 1.015, 1] }, { duration: 380, easing: 'ease-out' })
    a.classList.add('copiou')
    aviso.textContent = 'E-mail copiado: ' + a.dataset.copia
    clearTimeout(volta)
    volta = setTimeout(() => {
      a.classList.remove('copiou')
      aviso.textContent = ''
    }, 1900)
  })
}
