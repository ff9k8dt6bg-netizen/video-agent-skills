// node post.js start end out.mp4  (seconds) -> graded, captioned 1080x1920 frames from Blender renders
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const D=__dirname,fps=30,s=+process.argv[2],e=+process.argv[3],out=process.argv[4];
const cuts=JSON.parse(fs.readFileSync(D+'/cuts.json')),words=JSON.parse(fs.readFileSync(D+'/vo.json')).words;
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});await pg.goto('file://'+D+'/post.html');
await pg.evaluate(w=>setWords(w),words);await pg.evaluate(()=>document.fonts.ready);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r','30',out]);
for(let i=Math.round(s*fps);i<Math.round(e*fps);i++){const t=i/fps;let k=0;while(k<cuts.length-2&&t>=cuts[k+1]-1e-6)k++;
 const nf=Math.round((cuts[k+1]-cuts[k])*30);let li=Math.min(nf,Math.round((t-cuts[k])*30)+1);
 const src=`file://${D}/frames/s${String(k+1).padStart(2,'0')}/${String(li).padStart(4,'0')}.jpg`;
 await pg.evaluate(([a,b,c])=>frame(a,b,c),[src,t,i]);const buf=await pg.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
