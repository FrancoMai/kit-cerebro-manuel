console.error('RETIRADO (SEGURIDAD META, Franco 2026-12-03): este script maneja Facebook con la sesion de Franco. Usar la API oficial; si no se puede, Claude in Chrome.'); process.exit(1);
// Sonda: elige IG y vuelca el bloque Destino (env AD). No guarda ni publica.
module.exports = async (p) => {
  await p.goto('<URL><ID>&selected_ad_ids='+process.env.AD, {waitUntil:'domcontentloaded'});
  await p.waitForTimeout(12000);
  const t = p.getByText('Selecciona una cuenta de Instagram').first();
  if (await t.count()) { await t.scrollIntoViewIfNeeded(); await t.click(); await p.waitForTimeout(2500); await p.getByText('Usar página de Facebook', {exact:true}).first().click(); await p.waitForTimeout(8000); }
  const txt = await p.evaluate(() => document.body.innerText);
  const L = txt.split('\n'); const i = L.findIndex(l=>l==='Destino');
  require("fs").writeFileSync(process.env.TEMP+"/sonda.txt", txt); return "ok "+L.length;
};
