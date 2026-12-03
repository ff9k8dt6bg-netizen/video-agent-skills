// node stl.js dir out.jpg t1,t2,...  -> planche de vignettes 270x480
const {chromium}=require('playwright');const D=process.env.OUT||'/tmp/verif';require('fs').mkdirSync(D,{recursive:true});const {execSync}=require('child_process');
(async()=>{const [dir,out,ts]=process.argv.slice(2);const T=ts.split(',').map(Number);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CERR',m.text())});
await p.goto('file://'+dir+'/index.html');await p.waitForFunction('window.READY===true',{timeout:120000});
const fs=[];for(const [i,t] of T.entries()){await p.evaluate(t=>renderAt(t),t);const f=`${D}/_s${i}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:80});fs.push(f)}
await b.close();execSync(`python3 -c "
from PIL import Image
fs='${fs.join(',')}'.split(',');W=270;H=480;cols=min(6,len(fs));rows=(len(fs)+cols-1)//cols
c=Image.new('RGB',(W*cols,H*rows))
for i,f in enumerate(fs):c.paste(Image.open(f).resize((W,H)),((i%cols)*W,(i//cols)*H))
c.save('${out}')"`)})();
