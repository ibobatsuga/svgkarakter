// Render pratinjau + hitung kesiapan rig: grup level-1, lingkaran sendi, kepala (rambut+mata), dsb.
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{const [dir,outdir]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:1000}});
const report={};
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.svg')).sort()){
  await p.goto('file://'+path.join(dir,f));
  const info=await p.evaluate(()=>{const svg=document.querySelector('svg');const vb=svg.viewBox.baseVal;svg.setAttribute('width',1500);svg.setAttribute('height',1500*vb.height/vb.width);
    const objs=document.getElementById('OBJECTS')||svg;const kids=[...objs.children].filter(c=>c.tagName==='g');
    const circles=[...svg.querySelectorAll('circle')].map(c=>Math.round(c.r.baseVal.value*20)/10);
    const hist={};circles.forEach(d=>hist[d]=(hist[d]||0)+1);
    const top=Object.entries(hist).sort((a,b)=>b[1]-a[1]).slice(0,6).map(([d,n])=>`Ø${d}×${n}`).join(' ');
    return {vb:[vb.width,vb.height],groups:kids.length,paths:svg.querySelectorAll('path,polygon,circle,ellipse,rect').length,circles:top,
      bg:!!document.getElementById('BACKGROUND'),ids:[...svg.querySelectorAll('g[id]')].map(g=>g.id).filter(i=>!/^XMLID|OBJECTS|BACKGROUND/.test(i)).slice(0,12)};});
  report[f]=info; await p.screenshot({path:path.join(outdir,f.replace('.svg','.png'))});
}
console.log(JSON.stringify(report,null,1));await b.close();})();
