// node render.js frames <start> <end> <out.mp4>   |   node render.js stills t1,t2,... outdir
const {chromium}=require('playwright'); const {spawn}=require('child_process'); const fs=require('fs');
(async()=>{
  const mode=process.argv[2]; const words=JSON.parse(fs.readFileSync(__dirname+'/vo.json')).words;
  const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  pg.on('pageerror',e=>console.error('PAGEERR',e.message));
  await pg.goto('file://'+__dirname+'/anim.html'); await pg.evaluate(w=>setWords(w),words);
  await pg.evaluate(()=>document.fonts.ready);
  if(mode==='stills'){
    const ts=process.argv[3].split(',').map(Number), od=process.argv[4]; fs.mkdirSync(od,{recursive:true});
    for(const t of ts){await pg.evaluate(t=>renderAt(t),t); await pg.screenshot({path:`${od}/t${t.toFixed(2).padStart(6,'0')}.jpg`,type:'jpeg',quality:85});}
  } else {
    const fps=30, s=+process.argv[3], e=+process.argv[4], outp=process.argv[5];
    const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-r',''+fps,outp]);
    for(let i=Math.round(s*fps);i<Math.round(e*fps);i++){await pg.evaluate(t=>renderAt(t),i/fps); const buf=await pg.screenshot({type:'jpeg',quality:93}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));}
    ff.stdin.end(); await new Promise(r=>ff.on('close',r));
  }
  await b.close();
})();
