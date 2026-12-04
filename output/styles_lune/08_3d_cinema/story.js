// Timeline commune aux 10 styles : "un astronaute qui plante un drapeau sur la Lune" (6 s).
// story(t) renvoie des paramètres normalisés ; chaque style les traduit dans son propre rendu.
(function(){
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const io=u=>{u=cl(u);return u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2};
const eo=u=>1-Math.pow(1-cl(u),3);
const back=u=>{u=cl(u);const c=1.7;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
window.EASE={cl,io,eo,back,lerp:(a,b,u)=>a+(b-a)*u};
window.story=function(t){
  const walk=cl(t/2.0);                       // 0-2 s : marche
  const walking=t<2.0?1:Math.max(0,1-(t-2.0)/.25);
  const phase=Math.min(t,2.1)*5.2;             // phase du pas
  const hop=Math.abs(Math.sin(phase))*walking; // sautillement (faible gravité)
  const raise=io((t-2.1)/1.4);                 // 2.1-3.5 s : lève le drapeau
  const plant=eo((t-3.55)/.45);                // 3.55-4.0 s : enfonce le mât
  const impact=3.95;                           // poussière
  const dust=t>=impact?t-impact:-1;
  const unfurl=back((t-4.15)/.7);              // 4.15-4.85 s : le drapeau se déploie
  const salute=io((t-4.7)/.5);                 // 4.7-5.2 s : salut
  const wave=t;                                // ondulation du drapeau
  const cam=t/6;                               // progression caméra 0..1
  return {t,walk:eo(walk),walking,phase,hop,raise,plant,dust,unfurl,salute,wave,cam};
};
})();
// ---- squelette commun (vue de profil, repère 1080x1920, sol à y=G) ----
(function(){
const {cl,eo,lerp}=EASE; const G=1330, D2R=Math.PI/180;
window.G_GROUND=G;
window.rig2d=function(t){
  const S=story(t); const ax=lerp(-160,430,S.walk), lift=S.hop*34, gy=G-lift;
  const P=(x,y)=>({x,y});
  const head=P(ax,gy-405), neck=P(ax,gy-320), pelvis=P(ax,gy-150);
  const legA=sd=>sd*Math.sin(S.phase)*28*S.walking*D2R;
  const hipL=P(ax-26,gy-150), hipR=P(ax+26,gy-150);
  const footL=P(hipL.x+Math.sin(legA(1))*140,hipL.y+Math.cos(legA(1))*140), footR=P(hipR.x+Math.sin(legA(-1))*140,hipR.y+Math.cos(legA(-1))*140);
  const kneeL=P((hipL.x+footL.x)/2+6,(hipL.y+footL.y)/2), kneeR=P((hipR.x+footR.x)/2+6,(hipR.y+footR.y)/2);
  const backA=(-Math.sin(S.phase)*30*S.walking+lerp(0,10,S.raise))*D2R;
  const shB=P(ax-50,gy-300), handB=P(shB.x+Math.sin(backA)*120,shB.y+Math.cos(backA)*120), elbB=P((shB.x+handB.x)/2-8,(shB.y+handB.y)/2);
  const ang=lerp(-38,0,S.raise)*D2R, planted=S.plant>=1, PL=560;
  const baseX=ax+lerp(70,120,S.raise), baseY=lerp(lerp(G-210,G-300,S.raise),G+40,S.plant)-lift*(1-S.plant);
  const pb=planted?P(ax+120,G+40):P(baseX,baseY), pt=P(pb.x+Math.sin(ang)*PL,pb.y-Math.cos(ang)*PL);
  const shF=P(ax+46,gy-300); let handF,elbF;
  if(S.salute>0&&planted){const a1=lerp(30,155,S.salute)*D2R;elbF=P(shF.x+Math.sin(a1)*80,shF.y+Math.cos(a1)*60*(1-S.salute)-S.salute*95);handF=P(lerp(elbF.x+30,ax+52,S.salute),lerp(elbF.y+70,gy-430,S.salute))}
  else{handF=P(pb.x+Math.sin(ang)*PL*.35,pb.y-Math.cos(ang)*PL*.35);elbF=P((shF.x+handF.x)/2+30,(shF.y+handF.y)/2+25)}
  const fw=230*cl(S.unfurl,0,1.2), fh=150;
  const flagY=(u)=>Math.sin(u*5-S.wave*7)*14*u;     // ondulation (décalage vertical)
  const steps=[];const n=Math.floor(Math.min(t,2.0)*5.2/Math.PI*2);
  for(let i=1;i<=n;i++){const u=eo(i*Math.PI/2/5.2/2.0);const fx=lerp(-160,430,u)+(i%2?-18:18);if(fx<ax-30)steps.push(fx)}
  return {S,G,ax,gy,lift,head,headR:92,neck,pelvis,hipL,hipR,kneeL,kneeR,footL,footR,shB,elbB,handB,shF,elbF,handF,pb,pt,planted,ang,fw,fh,flagY,steps,
          dust:S.dust,rolled:!(planted||S.plant>0)};
};
// conversion vers un monde 3D (unités ~ mètres : astronaute ≈ 2,1 m casque compris), x vers la droite, y vers le haut, z = 0 plan de marche
window.toWorld=function(p){return {x:(p.x-430)/240,y:(G-p.y)/240,z:0}};
})();
