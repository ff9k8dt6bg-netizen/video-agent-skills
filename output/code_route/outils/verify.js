// node verify.js dir out.jpg t1,t2,...  -> pour chaque t : gros plan Lumo + image entière avec la cible marquée + sous-titre + consigne
const {chromium}=require('playwright');const D=process.env.OUT||'/tmp/verif';require('fs').mkdirSync(D,{recursive:true});const {execSync}=require('child_process');const fsx=require('fs');
(async()=>{const [dir,out,ts]=process.argv.slice(2);const T=ts.split(',').map(Number);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('file://'+dir+'/index.html');await p.waitForFunction('window.READY===true',{timeout:120000});
const rows=[];for(const [i,t] of T.entries()){const info=await p.evaluate(t=>{renderAt(t);const c=cueAt(t);let ci=0;for(let k=0;k<CUES.length;k++)if(t>=CUES[k][0])ci=k;
  const W=TL.words;let j=-1;W.forEach((w,k)=>{if(w.t0<=t+.01)j=k});let a=j,z=j;if(j>=0){while(a>0&&!/[.?!…]$/.test(W[a-1].w))a--;while(z<W.length-1&&!/[.?!…]$/.test(W[z].w))z++}const sent=j<0?'':W.slice(a,z+1).map(w=>w.w).join(' ');
  return {cue:c,s:CUES[ci].s,cap:(document.querySelector('#cap')||{}).innerText||'',card:sent}},t);
 const f=`${D}/_v${i}.png`;await p.screenshot({path:f});rows.push({f,t,...info})}
await b.close();fsx.writeFileSync(`${D}/_v.json`,JSON.stringify(rows));
execSync(`python3 ${__dirname}/vsheet.py ${out}`,{stdio:'inherit'})})();
