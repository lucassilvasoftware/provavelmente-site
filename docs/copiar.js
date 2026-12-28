// Clicar no e-mail de contato copia o endereço. Sem acesso à área de transferência, abre o programa de e-mail.
const aviso = document.createElement('p')
aviso.className = 'so-leitor'
aviso.setAttribute('role', 'status')
document.body.append(aviso)
for (const a of document.querySelectorAll('[data-copia]')) {
  const alvo = a.querySelector('span') || a
  const original = alvo.textContent
  let volta
  a.addEventListener('click', async ev => {
    if (ev.ctrlKey || ev.metaKey || ev.shiftKey) return
    ev.preventDefault()
    try { await navigator.clipboard.writeText(a.dataset.copia) } catch { location.href = a.href; return }
    if (!a.classList.contains('copiou')) alvo.style.minWidth = alvo.getBoundingClientRect().width + 'px'
    a.classList.add('copiou')
    alvo.textContent = 'E-mail copiado!'
    aviso.textContent = 'E-mail copiado: ' + a.dataset.copia
    clearTimeout(volta)
    volta = setTimeout(() => {
      a.classList.remove('copiou')
      alvo.textContent = original
      alvo.style.minWidth = aviso.textContent = ''
    }, 1800)
  })
}
