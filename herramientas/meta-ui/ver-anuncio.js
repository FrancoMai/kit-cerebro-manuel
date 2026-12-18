console.error('RETIRADO (SEGURIDAD META, Franco 2026-12-03): este script maneja Facebook con la sesion de Franco. Usar la API oficial; si no se puede, Claude in Chrome.'); process.exit(1);
module.exports = async (p) => {
  await p.goto('<URL><ID>&selected_ad_ids='+process.env.AD, {waitUntil:'domcontentloaded'});
  await p.waitForTimeout(12000);
  const seen = new Set(); const out = [];
  const grab = async () => { const t = await p.evaluate(() => document.body.innerText); for (const l of t.split('\n')) { const s = l.trim(); if (s && !seen.has(s)) { seen.add(s); out.push(s); } } };
  await grab();
  for (let i = 0; i < 40; i++) {
    await p.evaluate(() => { document.querySelectorAll('div').forEach(d => { if (d.scrollHeight > d.clientHeight + 50 && getComputedStyle(d).overflowY.match(/auto|scroll/)) d.scrollTop += 500; }); });
    await p.waitForTimeout(500); await grab();
  }
  require('fs').writeFileSync(process.env.OUT, out.join('\n'));
  return 'lineas ' + out.length;
};
