console.error('RETIRADO (SEGURIDAD META, Franco 2026-12-03): este script maneja Facebook con la sesion de Franco. Usar la API oficial; si no se puede, Claude in Chrome.'); process.exit(1);
// 2026-12-02 (Franco: "esto no puede pasar mas en ningun chat"). Abrir un anuncio PUBLICADO en el editor de
// Meta deja solo un borrador "ACTUALIZADO: Contenido". Esto descarta TODOS los borradores de CP CEREBRO
// (nuestras campanas se crean por Graph ya publicadas: un borrador de cuenta siempre es sobrante, regla 65).
// Uso: node ../chrome-trabajo/cdp-page.js <TAB> descartar-borradores-cdp.js   -> imprime 'BORRADORES 0' si quedo limpio.
const sleep = ms => new Promise(r => setTimeout(r, ms));
module.exports = async (send) => {
  const ev = async e => (await send('Runtime.evaluate', { expression: e, returnByValue: true })).result.value;
  const click = async p => { for (const t of ['mousePressed','mouseReleased']) await send('Input.dispatchMouseEvent', { type: t, x: p[0], y: p[1], button: 'left', clickCount: 1 }); };
  const cnt = async () => { const t = await ev('document.body.innerText'); const m = t.match(/Revisar y publicar \((\d+)\)/); return m ? +m[1] : 0; };
  const pos = re => ev(`(()=>{const root=${re.dlg ? "[...document.querySelectorAll('[role=dialog]')].find(x=>/Descartar borradores/.test(x.innerText))" : 'document'};if(!root)return null;const e=[...root.querySelectorAll('*')].filter(x=>x.childElementCount===0&&${re.rx}.test((x.textContent||'').trim()));if(!e.length)return null;const c=e[e.length-1].closest('[role=button],button')||e[e.length-1];const b=c.getBoundingClientRect();return b.width?[b.x+b.width/2,b.y+b.height/2]:null})()`);
  await send('Page.navigate', { url: '<URL><ID>' });
  await sleep(15000);
  for (let v = 0; v < 3; v++) {
    if (!(await cnt())) return 'BORRADORES 0';
    const b = await pos({ rx: '/^Descartar borradores$/' }); if (!b) { await sleep(5000); continue; }
    await click(b); await sleep(3000);
    const ok = await pos({ dlg: 1, rx: '/^Descartar$/' }); if (ok) await click(ok);
    await sleep(8000); await send('Page.reload'); await sleep(15000);
  }
  return 'BORRADORES ' + (await cnt());
};
