// Gera docs/img/email-logo.png e email-clique.png. Precisa do Playwright.
const { chromium } = require('playwright'), fs = require('fs'), R = __dirname + '/..'
const letra = fs.readFileSync(R + '/docs/letra.woff2').toString('base64')
const inicio = fs.readFileSync(R + '/docs/index.html', 'utf8')
const cara = inicio.match(/<svg class="cara".*?<\/svg>/)[0], ondas = inicio.match(/<svg[^>]*class="ondas".*?<\/svg>/)[0]
const css = `@font-face{font-family:B;src:url(data:font/woff2;base64,${letra});font-weight:200 800}*{box-sizing:border-box}body{margin:0;font-family:B;letter-spacing:-.045em;font-weight:800;color:#0F1418}
.g{background-image:linear-gradient(var(--l) 1px,transparent 1px),linear-gradient(90deg,var(--l) 1px,transparent 1px);background-size:44px 44px;position:relative;overflow:hidden}
.ondas{width:34px;fill:none;stroke:#0F1418;stroke-width:5;stroke-linecap:round}
#logo{width:600px;height:76px;background-color:#E0793A;--l:transparent;display:flex;align-items:center;gap:11px;padding-left:28px;font-size:25px;letter-spacing:-.03em}
#clique{width:544px;height:236px;background-color:#0F1418;--l:#ffffff12}
.t{position:absolute;white-space:nowrap;padding:.02em .2em .13em;border-radius:.09em;font-size:66px;line-height:1.15}
.a{left:26px;top:34px;background:#FBFAF6;rotate:-3deg}.b{left:40px;top:122px;background:#E0793A;rotate:2deg}.cara{position:absolute;width:196px;right:22px;top:20px;rotate:6deg}`
;(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 620, height: 400 }, deviceScaleFactor: 2 })
  await p.setContent(`<style>${css}</style><div id="logo" class="g">${ondas}provavelmente</div><div id="clique" class="g"><span class="t a">Falta um</span><span class="t b">clique</span>${cara}</div>`)
  await p.evaluate(() => document.fonts.ready)
  for (const n of ['logo', 'clique']) await p.locator('#' + n).screenshot({ path: `${R}/docs/img/email-${n}.png` })
  await b.close()
})()
