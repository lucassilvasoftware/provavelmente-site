{
  // Confere o e-mail antes de mandar e sugere a correção dos erros comuns, como gmial.com.
  const comuns = ['gmail.com', 'hotmail.com', 'outlook.com', 'yahoo.com', 'yahoo.com.br', 'icloud.com', 'live.com', 'uol.com.br', 'bol.com.br', 'terra.com.br']
  const existem = [...comuns, 'hotmail.com.br', 'outlook.com.br', 'ymail.com', 'gmx.com', 'gmx.net', 'mail.com', 'email.com', 'me.com', 'mac.com', 'msn.com', 'live.com.pt', 'aol.com', 'ig.com.br', 'globo.com', 'proton.me']
  const distancia = (a, b) => {
    const m = Array.from({ length: a.length + 1 }, (_, i) => [i])
    for (let j = 1; j <= b.length; j++) m[0][j] = j
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
      m[i][j] = Math.min(m[i - 1][j] + 1, m[i][j - 1] + 1, m[i - 1][j - 1] + (a[i - 1] !== b[j - 1]))
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) m[i][j] = Math.min(m[i][j], m[i - 2][j - 2] + 1)
    }
    return m[a.length][b.length]
  }
  const sugestao = dominio => {
    if (existem.includes(dominio)) return ''
    const [perto] = comuns.map(c => [distancia(dominio, c), c]).sort((a, b) => a[0] - b[0])
    if (perto[0] <= (perto[1].length > 8 ? 2 : 1)) return perto[1]
    const final = dominio.replace(/\.(con|cim|vom|comm|cpm|ocm|xom)$/, '.com').replace(/\.combr$/, '.com.br')
    return final === dominio ? '' : final
  }
  const valido = /^[^\s@,;:<>()"]+@([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}$/i
  for (const f of document.querySelectorAll('form.cadastro')) {
    const campo = f.elements.email_address
    const aviso = document.createElement('p')
    aviso.className = 'aviso'
    aviso.setAttribute('role', 'alert')
    aviso.hidden = true
    const linha = campo.closest('.campos') || campo
    linha.after(aviso)
    let aceito = ''
    campo.addEventListener('input', () => { aviso.hidden = true })
    f.noValidate = true
    f.addEventListener('submit', ev => {
      const email = campo.value = campo.value.trim()
      const [, dominio = ''] = email.toLowerCase().split('@')
      const certo = valido.test(email) && !email.includes('..')
      const troca = certo && email !== aceito && sugestao(dominio)
      if (certo && !troca) {
        try { sessionStorage.setItem('email', email) } catch {}
        return
      }
      ev.preventDefault()
      aviso.textContent = ''
      if (troca) {
        const novo = email.slice(0, email.indexOf('@') + 1) + troca
        const b = document.createElement('button')
        b.type = 'button'
        b.textContent = novo
        b.addEventListener('click', () => { campo.value = novo; aviso.hidden = true; f.requestSubmit() })
        aviso.append('Você quis dizer ', b, '? Se o seu está certo, toque em Quero o guia de novo.')
        aceito = email
      } else aviso.append('Esse e-mail parece incompleto. Confira e tente de novo.')
      aviso.hidden = false
      if (!troca) campo.focus()
    })
  }

  // página de depois do cadastro
  const para = document.getElementById('para')
  if (para) {
    let email = ''
    try { email = sessionStorage.getItem('email') || '' } catch {}
    if (email) {
      const b = document.createElement('b')
      b.className = 'endereco'
      b.textContent = email
      para.prepend('Mandei para ', b, '. ')
    }
    const gmail = document.getElementById('gmail')
    // no iPhone não há um link que abra o app com segurança; no Android, este abre o app e, sem ele, o site
    if (/@gmail\.com$/i.test(email) && !/iPhone|iPad/.test(navigator.userAgent)) {
      if (/Android/.test(navigator.userAgent)) gmail.firstChild.href = 'intent://#Intent;action=android.intent.action.MAIN;category=android.intent.category.LAUNCHER;package=com.google.android.gm;S.browser_fallback_url=https%3A%2F%2Fmail.google.com%2F;end'
      gmail.hidden = false
    }
  }
}
