// Solo panel Impultienda (sin Facebook): pega META_TOKEN como CAPI del pixel, sin imprimirlo.
const ENVNAME='META_TOKEN'; const [pixel, sub]=process.argv.slice(2);
const sleep = ms => new Promise(r=>setTimeout(r,ms));
async function tab(url){ const t = await (await fetch('http://127.0.0.1:9333/json/new?'+encodeURIComponent(url),{method:'PUT'})).json(); return t; }
async function conn(t){ const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise((a,b)=>{ws.onopen=a;ws.onerror=b;}); let id=0; const p=new Map();
 ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&p.has(m.id)){p.get(m.id)(m.result); p.delete(m.id);}};
 const send=(method,params={})=>new Promise(r=>{const i=++id; p.set(i,r); ws.send(JSON.stringify({id:i,method,params}));});
 const ev=async e=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result.value; return {send,ev,ws}; }
(async()=>{ let tok=(process.env[ENVNAME]||'').trim(); if(!tok){console.log('ERROR: variable vacia');process.exit(5);}
 const t2 = await tab(`https://impultienda.ar/dashboard/${sub}/configuracion?tab=tracking`); const b = await conn(t2); await b.send('Page.bringToFront'); await sleep(3000); await b.send('Page.reload'); await sleep(30000);
 await b.ev(`(()=>{const x=Array.from(document.querySelectorAll('button')).find(e=>(e.innerText||'').trim()==='Editar');if(x)x.click();return !!x;})()`); await sleep(4000); // panel nuevo: filas de pixel detras de Editar (2026-12-02)
 const idx = await b.ev(`(()=>{const l=Array.from(document.querySelectorAll('input,textarea'));const p=l.findIndex(i=>i.value===${JSON.stringify(pixel)});return p<0?-1:p+1;})()`);
 if(idx<0){console.log('ERROR: el pixel no esta en la tienda');process.exit(4);}
 await b.ev(`(()=>{const i=document.querySelectorAll('input,textarea')[${idx}];i.focus();i.select();})()`);
 await b.send('Input.insertText',{text:tok}); tok=null;
 await b.ev(`(()=>{const x=Array.from(document.querySelectorAll('button')).filter(b=>b.innerText.trim()==='Guardar cambios').pop();x.click();})()`);
 await sleep(5000); await b.send('Page.close').catch(()=>{}); b.ws.close();
 console.log('OK token generado y pegado en '+sub+' (no se muestra). Verificar: impultienda_configurar_tracking sin datos = "con token".');
 process.exit(0);
})();
