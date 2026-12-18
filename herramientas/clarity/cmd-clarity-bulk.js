const fs=require('fs');const sleep=ms=>new Promise(r=>setTimeout(r,ms));
module.exports = async (send) => {
  const ev=async(e)=>(await send('Runtime.evaluate',{expression:e,returnByValue:true})).result.value;
  const L=JSON.parse(fs.readFileSync(process.env.CL_LISTA||'~/cerebro/_staging/clarity/tiendas.json','utf8'));
  const out='~/cerebro/_staging/clarity/ids.txt';
  for(const [nom,id,sub] of L){
    try{
      await send('Page.navigate',{url:'https://clarity.microsoft.com/projects'}); for(let k=0;k<20;k++){await sleep(1000);if(await ev(`!![...document.querySelectorAll('button')].find(b=>/Nuevo proyecto/.test(b.innerText))`))break;}
      await ev(`[...document.querySelectorAll('button')].find(b=>/Nuevo proyecto/.test(b.innerText)).click()`); for(let k=0;k<15;k++){await sleep(1000);if(await ev(`!![...document.querySelectorAll('input')].find(i=>/www\.contoso/.test(i.placeholder))`))break;}
      await ev(`(()=>{const t=[...document.querySelectorAll('button')].find(b=>b.id=='Pivot37-Tab0'||/^Sitio web$/.test(b.innerText.trim()));if(t)t.click()})()`); await sleep(1000);
      const ok=await ev(`(()=>{const ins=[...document.querySelectorAll('input')];const a=ins.find(i=>/Contoso/.test(i.placeholder)&&!/www/.test(i.placeholder)),b=ins.find(i=>/www\.contoso/.test(i.placeholder));if(!a||!b)return 'noinputs';const s=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;s.call(a,${JSON.stringify(nom+' '+sub)});a.dispatchEvent(new Event('input',{bubbles:true}));s.call(b,${JSON.stringify(sub+'.impultienda.ar')});b.dispatchEvent(new Event('input',{bubbles:true}));const d=[...document.querySelectorAll('[id^=Dropdown],[role=dialog] button,[role=combobox]')].find(x=>/Seleccionar uno/.test(x.innerText));d.click();return 'ok'})()`);
      if(ok!=='ok'){fs.appendFileSync(out,`${nom}|${id}|ERROR ${ok}\n`);continue;}
      await sleep(800);
      await ev(`[...document.querySelectorAll('[role=option]')].find(e=>e.innerText=='Comercio').click()`); await sleep(700);
      await ev(`[...document.querySelectorAll('button')].find(b=>/Agregar nuevo proyecto/.test(b.innerText)).click()`); await sleep(5000);
      const u=await ev('location.href'); const m=u.match(/view\/([a-z0-9]+)/);
      fs.appendFileSync(out,`${nom}|${id}|${m?m[1]:'ERROR '+u}\n`);
    }catch(e){fs.appendFileSync(out,`${nom}|${id}|ERROR ${e.message}\n`);}
  }
  return 'fin';
};
