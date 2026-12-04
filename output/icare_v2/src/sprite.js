// node sprite.js specs.json outdir  -> renders each spec (one per frame) to outdir/0001.png...
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const specs=JSON.parse(fs.readFileSync(process.argv[2]));const od=process.argv[3];fs.mkdirSync(od,{recursive:true});
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1040,height:760}});await pg.goto('file://'+__dirname+'/chars.html');const el=await pg.$('#sv');
for(let i=0;i<specs.length;i++){await pg.evaluate(o=>draw(o),specs[i]);await el.screenshot({path:`${od}/${String(i+1).padStart(4,'0')}.png`,omitBackground:true})}
await b.close()})();
