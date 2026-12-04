// Capture déterministe image par image : node capture.js [fps] [durée]
// Charge index.html (même dossier), appelle window.renderAt(t) pour chaque image, capture en PNG/JPEG via Playwright, encode en H.264 avec FFmpeg.
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{
  const dir=__dirname, fps=+(process.argv[2]||30), dur=+(process.argv[3]||6), out=path.join(dir,'video.mp4');
  const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
  const pg=await b.newPage({viewport:{width:1080,height:1920}});
  pg.on('pageerror',e=>console.error('PAGEERR',e.message)); pg.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});
  await pg.goto('file://'+path.join(dir,'index.html'));
  await pg.waitForFunction(()=>window.READY===true,null,{timeout:60000});
  await pg.evaluate(()=>document.fonts.ready);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-',
    '-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-r',String(fps),'-movflags','+faststart',out]);
  const N=Math.round(fps*dur);
  for(let i=0;i<N;i++){
    await pg.evaluate(t=>window.renderAt(t),i/fps);
    const buf=await pg.screenshot({type:'jpeg',quality:95});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close();
  console.log('OK',out,N,'images');
})();
