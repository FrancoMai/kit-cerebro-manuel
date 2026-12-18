console.error('RETIRADO (SEGURIDAD META, Franco 2026-12-03): este script maneja Facebook con la sesion de Franco. Usar la API oficial; si no se puede, Claude in Chrome.'); process.exit(1);
// Version CDP directa de ver-anuncio.js (2026-11-28): para node chrome-trabajo/cdp-page.js <TAB> este.js
// (playwright connectOverCDP se colgaba con muchas pestanas). Solo lectura: abre el editor y junta el texto
// visible + los valores de los campos (la URL de destino vive en un input, no en innerText).
const sleep = ms => new Promise(r => setTimeout(r, ms));
// 2026-11-28 b: el campo URL se renderiza tarde/colapsado/virtualizado. GRAB suma value, atributos (value, href,
// title, aria-label, data-*) con dominio, y LINK busca la URL de destino en todo el DOM (incluye shadow no).
const GRAB = "document.body.innerText + String.fromCharCode(10) + [...document.querySelectorAll('input,textarea')].map(i => i.value).filter(Boolean).join(String.fromCharCode(10)) + String.fromCharCode(10) + [...document.querySelectorAll('*')].flatMap(e => [...e.attributes].map(a => a.value)).filter(v => /impultienda\.ar/.test(v)).join(String.fromCharCode(10))";
const LINK = "(() => { const re = /https?:\/\/[a-z0-9.-]+\.impultienda\.ar[^\s\"']*/i; for (const i of document.querySelectorAll('input,textarea')) { const m = (i.value||'').match(re); if (m) return 'URL ' + m[0]; } for (const e of document.querySelectorAll('*')) for (const a of e.attributes) { const m = a.value.match(re); if (m) return 'URL ' + m[0]; } const m = document.body.innerText.match(re) || document.body.innerText.match(/[a-z0-9-]+\.impultienda\.ar/i); return m ? 'URL ' + m[0] : ''; })()";
const SCROLL_URL = "(() => { const el = [...document.querySelectorAll('input,textarea')].find(i => /url|sitio|web|link/i.test((i.getAttribute('aria-label')||'') + (i.placeholder||'') + (i.name||''))) || [...document.querySelectorAll('span,div,label')].find(e => /^(URL del sitio web|Sitio web|Destino)$/.test((e.textContent||'').trim())); if (el) { el.scrollIntoView({block:'center'}); return 1; } return 0; })()";
module.exports = async (send) => {
  const ev = async e => (await send('Runtime.evaluate', { expression: e, returnByValue: true })).result.value;
  await send('Page.navigate', { url: '<URL><ID>&selected_ad_ids=' + process.env.AD });
  await sleep(12000);
  const seen = new Set(); const out = [];
  const grab = async () => { const t = (await ev(GRAB)) || ''; for (const l of t.split('\n')) { const s = l.trim(); if (s && !seen.has(s)) { seen.add(s); out.push(s); } } };
  await grab();
  for (let i = 0; i < 70; i++) {
    await ev(`document.querySelectorAll('div').forEach(d => { if (d.scrollHeight > d.clientHeight + 50 && getComputedStyle(d).overflowY.match(/auto|scroll/)) d.scrollTop += 500; })`);
    await sleep(500); await grab();
  }
  // poll por condicion: hasta 15 s buscando la URL de destino (scroll a la seccion si esta colapsada)
  let link = '';
  for (let i = 0; i < 30 && !link; i++) { await ev(SCROLL_URL); await sleep(500); link = (await ev(LINK)) || ''; }
  if (link) out.push(link); await grab();
  require('fs').writeFileSync(process.env.OUT, out.join('\n'));
  return 'lineas ' + out.length;
};
