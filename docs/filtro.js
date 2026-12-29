// filtro da página de fontes: o endereço guarda a escolha (/fontes/#twitter)
const filtro = document.querySelector('.filtro')
const botoes = [...filtro.querySelectorAll('button')]
const itens = [...document.querySelectorAll('.lista li')]
const mostrar = id => {
  if (!botoes.some(b => b.dataset.filtro === id)) id = ''
  for (const b of botoes) b.setAttribute('aria-pressed', b.dataset.filtro === id)
  for (const li of itens) li.hidden = id !== '' && li.dataset.grupo !== id
}
filtro.addEventListener('click', ev => {
  const b = ev.target.closest('button')
  if (!b) return
  history.replaceState(null, '', b.dataset.filtro ? '#' + b.dataset.filtro : location.pathname)
  mostrar(b.dataset.filtro)
})
addEventListener('hashchange', () => mostrar(location.hash.slice(1)))
filtro.hidden = false
mostrar(location.hash.slice(1))
