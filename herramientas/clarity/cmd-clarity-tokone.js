const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const {execSync}=require('child_process');
module.exports = async (send, target, opt) => {
  const id=process.env.CLID;
  const ev=async(e)=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result.value;
  const ps=c=>execSync('powershell -NoProfile -Command "'+c+'"',{encoding:'utf8'});
  // 2026-11-28: busca por texto visible, aria-label o title (es+en), primero dentro del dialogo abierto.
  const real=async(re)=>{const p=await ev(`(()=>{const R=new RegExp(${JSON.stringify(re)},'i');const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0};const lab=e=>[(e.textContent||'').trim(),e.getAttribute('aria-label')||'',e.getAttribute('title')||''];const sc=document.querySelector('[role=dialog],[role=alertdialog]')||document;let b=[...sc.querySelectorAll('button,[role=button],a')].find(e=>vis(e)&&lab(e).some(t=>R.test(t)));if(!b&&sc!==document)b=[...document.querySelectorAll('button,[role=button],a')].find(e=>vis(e)&&lab(e).some(t=>R.test(t)));if(!b)return '';const r=b.getBoundingClientRect();return JSON.stringify({x:r.x+r.width/2,y:r.y+r.height/2,t:lab(b).join('/')})})()`);if(!p)throw new Error('sin boton '+re);const {x,y,t}=JSON.parse(p);if(process.env.SECO){console.log('SECO encontrado',re,'->',t);return;}for(const k of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type:k,x,y,button:'left',clickCount:1});};
  await send('Page.bringToFront'); // 2026-12-02: al frente ANTES de cargar (pestana de fondo no renderiza)
  await send('Page.navigate',{url:`https://clarity.microsoft.com/projects/view/${id}/settings#apiTokens`}); await sleep(20000);
  await ev(`(()=>{const e=[...document.querySelectorAll('button,a,[role=tab],[role=link],li,div,span')].find(e=>e.children.length===0&&/^(Exportar datos|Data export)$/i.test((e.textContent||'').trim()));e&&e.click();return !!e})()`); await sleep(4000);
  await real('^(Generar nuevo token|Generate new( API)? token)'); if(process.env.SECO) return 'SECO OK '+id+' (llego al boton, sin clic)'; await sleep(2500);
  const foc=await ev(`(()=>{const sc=document.querySelector('[role=dialog],[role=alertdialog]')||document;const i=sc.querySelector('input[placeholder^="Escribir"],input[placeholder^="Enter"],input[placeholder*="nombre" i],input[placeholder*="name" i]')||[...sc.querySelectorAll('input[type=text],input:not([type])')].find(e=>e.getBoundingClientRect().width>0);if(!i)return false;i.focus();return true})()`);
  if(!foc) throw new Error('sin campo de nombre del token');
  await send('Input.insertText',{text:'cd-'+Date.now().toString().slice(-7)}); await sleep(600);
  try{await real('^(Agregar|Add|Crear|Create|Generar|Generate)$');}catch(e){/* 2026-11-30: Clarity ya crea el token sin boton Agregar */} await sleep(5000);
  // 2026-11-30b: primero leer el token de la pantalla (input/textarea/texto del dialogo); portapapeles solo de respaldo (puede estar bloqueado).
  let tok=(await ev(`(()=>{const R=/eyJ[\\w-]+\\.[\\w-]+\\.[\\w-]+/;const sc=document.querySelector('[role=dialog],[role=alertdialog]')||document;for(const e of sc.querySelectorAll('input,textarea')){const m=(e.value||'').match(R);if(m)return m[0]}const m=(sc.innerText||'').match(R);return m?m[0]:''})()`))||'';
  if(!(/^eyJ/.test(tok)&&tok.length>200)){
    let old='';try{old=ps('Get-Clipboard -Raw');ps('Set-Clipboard -Value x');}catch(e){}
    await real('^(Copiar token|Copy token|Copiar|Copy)$'); await sleep(1000);
    try{tok=ps('Get-Clipboard -Raw').trim();}catch(e){tok='';}
    try{ps('Set-Clipboard -Value ([string]\''+old.replace(/'/g,"''").trim()+'\')');}catch(e){}
  }
  await real('^(Cerrar|Close|Listo|Done)$').catch(()=>{});
  if(/^eyJ/.test(tok)&&tok.length>200){
    const fs=require('fs');const F='~/herramientas/clarity-tokens.json';
    const st=fs.existsSync(F)?JSON.parse(fs.readFileSync(F,'utf8')):{};st[id]=tok;fs.writeFileSync(F,JSON.stringify(st,null,1));
    return 'OK '+id+' len='+tok.length;
  }
  return 'FALLO '+id+' len='+tok.length;
};
