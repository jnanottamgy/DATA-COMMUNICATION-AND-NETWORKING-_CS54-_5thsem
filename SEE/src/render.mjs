import fs from 'fs';
let pkg; try{pkg=await import('playwright')}catch{pkg=await import('/opt/node-tools/node_modules/playwright/index.js')}
const {chromium}=pkg.default??pkg; const [,,inp,out,qa]=process.argv;
const b=await chromium.launch({args:['--no-sandbox','--font-render-hinting=none']});
const p=await b.newPage({viewport:{width:650,height:980}});
await p.goto('file://'+inp,{waitUntil:'load'}); await p.emulateMedia({media:'print',colorScheme:'light'}); await p.evaluate(()=>document.fonts.ready);
if(qa){ // every diagram: text overlapping text, text leaving the canvas
  const r=await p.evaluate(()=>{const o=[];
    for(const s of document.querySelectorAll('figure svg')){const n=s.dataset.name||'?',vb=s.viewBox.baseVal,sr=s.getBoundingClientRect(),k=vb.width/sr.width;
      const T=[...s.querySelectorAll('text')].map(t=>{const r=t.getBoundingClientRect();return{t:t.textContent,rot:t.hasAttribute('transform'),x:(r.x-sr.x)*k,y:(r.y-sr.y)*k,w:r.width*k,h:r.height*k}});
      for(const a of T) if(a.x<-1||a.y<-3||a.x+a.w>vb.width+1||a.y+a.h>vb.height+3) o.push(`${n}: "${a.t}" leaves the canvas (${a.x.toFixed(0)},${a.y.toFixed(0)},${(a.x+a.w).toFixed(0)}/${vb.width},${(a.y+a.h).toFixed(0)}/${vb.height})`);
      for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],c=T[j]; if(a.rot||c.rot)continue; const ix=Math.min(a.x+a.w,c.x+c.w)-Math.max(a.x,c.x), iy=Math.min(a.y+a.h,c.y+c.h)-Math.max(a.y,c.y); if(ix>1.5&&iy>4.5) o.push(`${n}: "${a.t}" overlaps "${c.t}"`)}
      if(sr.width>652) o.push(`${n}: wider than the page (${sr.width.toFixed(0)})`)}
    for(const e of document.querySelectorAll('table,.work,.code,.fm,.cols>div')) if(e.scrollWidth>e.clientWidth+2) o.push(`overflow in <${e.tagName}.${e.className}> "${e.textContent.slice(0,50)}"`);
    return o});
  fs.writeFileSync(qa,r.join('\n')); console.log('diagram/layout issues:',r.length); r.slice(0,60).forEach(x=>console.log('  -',x));
}
await p.pdf({path:out,preferCSSPageSize:true,printBackground:true,outline:true,tagged:true});
await b.close();
