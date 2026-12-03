# Procedural SFX + music bed + mix with VO (ducking). Output: audio/mix.wav
import numpy as np, json, subprocess, soundfile as sf
from scipy.signal import butter, sosfilt
SR=44100; DUR=46.1; N=int(DUR*SR); rng=np.random.default_rng(7)
def t_(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def env(n,a,r):
    e=np.ones(n); A=int(a*SR); Rr=int(r*SR)
    if A: e[:A]=np.linspace(0,1,A)
    if Rr: e[-Rr:]*=np.linspace(1,0,Rr)
    return e
def norm(x,pk=0.9): return x/(np.max(np.abs(x))+1e-9)*pk
def load(p):
    a=subprocess.run(['ffmpeg','-v','0','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32).copy()
SFXD='/home/user/video-agent-skills/skills/short-editing/assets/sfx/'
# ---- generators ----
def crack(intensity=1.0,d=0.35):
    n=int(d*SR); x=np.zeros(n)
    for k in range(int(6+10*intensity)):
        p=int(rng.uniform(0,0.6)*n*(k/16+0.1)); L=int(rng.uniform(0.002,0.012)*SR)
        if p+L<n: x[p:p+L]+=rng.normal(0,1,L)*np.exp(-np.arange(L)/(L/4))*rng.uniform(.4,1)
    x=hp(x,900)+0.5*bp(x,2000,6000)
    t=t_(d); x+=0.3*np.sin(2*np.pi*(2400-1200*t)*t)*np.exp(-t*30)
    return norm(x,0.9*intensity)
def creak(d=0.8,f0=180):
    t=t_(d); f=f0+40*np.sin(2*np.pi*1.7*t)+rng.normal(0,4,len(t)).cumsum()*0.02
    ph=2*np.pi*np.cumsum(f)/SR; saw=2*(ph/(2*np.pi)%1)-1
    # stick-slip: pulsed amplitude
    am=(np.sin(2*np.pi*23*t)>0.3).astype(float); am=lp(am,60)
    x=bp(saw*am,300,2500)+0.4*bp(saw*am,900,1300,4)
    return norm(x*env(len(t),0.05,0.2),0.6)
def boom(d=1.6):
    t=t_(d); f=70*np.exp(-t*2)+28; x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2)
    nz=lp(rng.normal(0,1,len(t)),900)*np.exp(-t*4)
    return norm(x+0.6*nz,0.95)
def tear(d=1.3):
    t=t_(d); nz=rng.normal(0,1,len(t)); x=np.zeros(len(t))
    for fc in (500,1100,2300):
        x+=bp(nz,fc*0.8,fc*1.25,4)*(0.6+0.4*np.sin(2*np.pi*(9+fc/300)*t))
    x*=np.exp(-t*1.8); x+=0.5*crack(1,d)[:len(t)]
    return norm(x,0.9)
def jet_pass(d=2.2,up=False):
    t=t_(d); nz=rng.normal(0,1,len(t)); roar=lp(nz,1400)+0.3*bp(nz,2000,5000)
    whf=(3200+1500*t/d) if up else (4200-1600*t/d)
    whine=0.25*np.sin(2*np.pi*np.cumsum(np.full(len(t),1.0)*whf)/SR)
    shape=np.sin(np.pi*t/d)**2 if not up else np.clip(t/d*1.4,0,1)**1.5
    return norm((roar+whine)*shape,0.7)
def wind(d):
    t=t_(d); nz=rng.normal(0,1,len(t)); x=bp(nz,250,1800)*(0.6+0.4*np.sin(2*np.pi*0.6*t))
    return norm(x*env(len(t),0.05,0.3),0.35)
def applause(d=2.5):
    n=int(d*SR); x=np.zeros(n)
    for k in range(int(d*260)):
        p=rng.integers(0,n-400); L=rng.integers(120,380); x[p:p+L]+=rng.normal(0,1,L)*np.exp(-np.arange(L)/60)*rng.uniform(.3,1)
    x=bp(x,700,5000); 
    # crowd murmur
    m=bp(rng.normal(0,1,n),200,700)*(0.5+0.5*np.sin(2*np.pi*3*np.arange(n)/SR+rng.uniform()))
    return norm((x+0.5*m)*env(n,0.3,0.8),0.45)
def pop(f=900):
    t=t_(0.12); x=np.sin(2*np.pi*(f*np.exp(-t*12))*t)*np.exp(-t*35); return norm(x,0.6)
def hiss(d=1.0,rise=True):
    t=t_(d); nz=hp(rng.normal(0,1,len(t)),2500); sh=(t/d) if rise else (1-t/d)
    return norm(nz*np.sin(np.pi*np.clip(sh,0,1)/1.0*0.5+0.0)*env(len(t),0.08,0.15),0.35)
def squeak(d=0.85):
    t=t_(d); f=900-450*(t/d)+60*np.sin(2*np.pi*14*t); x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))
    x=bp(x,500,3000)*(0.6+0.4*np.sin(2*np.pi*11*t)); return norm(x*env(len(t),0.03,0.15),0.35)
def whoosh(d=0.45):
    t=t_(d); nz=rng.normal(0,1,len(t)); out=np.zeros(len(t)); bl=512
    for i in range(0,len(t),bl):
        fc=400+3000*np.sin(np.pi*i/len(t)); out[i:i+bl]=bp(nz[i:i+bl+0],fc*0.7,fc*1.3)[:len(out[i:i+bl])]
    return norm(lp(out,6000)*np.sin(np.pi*t/d)**2,0.5)
def tick(): t=t_(0.05); return norm(hp(rng.normal(0,1,len(t)),3000)*np.exp(-t*160),0.5)
def clank():
    t=t_(0.4); x=sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in ((620,9),(1530,12),(2710,15),(3900,20)))
    return norm(x+0.3*hp(rng.normal(0,1,len(t)),2000)*np.exp(-t*60),0.35)
def splash(d=1.6):
    t=t_(d); nz=rng.normal(0,1,len(t)); x=lp(nz,2500)*np.exp(-t*3)+0.5*bp(nz,3000,8000)*np.exp(-t*6)
    for k in range(25):
        p=int(rng.uniform(0.1,1.2)*SR); L=int(0.03*SR)
        if p+L<len(t): tt=np.arange(L)/SR; x[p:p+L]+=0.3*np.sin(2*np.pi*(600+2000*tt/0.03+rng.uniform(0,500))*tt)*np.exp(-tt*80)
    return norm(x,0.8)
def bubbles(d):
    n=int(d*SR); x=np.zeros(n)
    for k in range(int(d*22)):
        p=rng.integers(0,n-3000); L=int(rng.uniform(0.02,0.06)*SR); tt=np.arange(L)/SR; f0=rng.uniform(400,1200)
        x[p:p+L]+=np.sin(2*np.pi*(f0+f0*3*tt/0.05)*tt)*np.exp(-tt*50)
    return norm(lp(x,3000)*env(n,0.2,0.3),0.3)
def thump(f=55):
    t=t_(0.25); return norm(np.sin(2*np.pi*f*t)*np.exp(-t*18)+0.2*lp(rng.normal(0,1,len(t)),300)*np.exp(-t*30),0.6)
def ding(f=1318.5):
    t=t_(2.4); x=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*dd) for m,a,dd in ((1,1,1.6),(2.0,.35,2.5),(2.76,.25,3.5),(5.4,.12,6),(0.5,.2,2)))
    return norm(x*env(len(t),0.003,0.3),0.7)
def shimmer(d=1.2):
    out=np.zeros(int(d*SR))
    for i,f in enumerate([1046,1318,1568,2093,2637]):
        p=int(i*0.12*SR); t=t_(0.8); s=np.sin(2*np.pi*f*t)*np.exp(-t*5)
        out[p:p+len(t)]+=s[:len(out)-p]
    return norm(out,0.35)
def crackle(d):
    n=int(d*SR); x=np.zeros(n)
    for k in range(int(d*30)):
        p=rng.integers(0,n-800); L=rng.integers(80,500); x[p:p+L]+=rng.normal(0,1,L)*np.exp(-np.arange(L)/60)*rng.uniform(.2,1)
    return norm(bp(x,600,6000)+0.4*lp(rng.normal(0,1,n),400),0.3)*env(n,.15,.3)
def flap():
    t=t_(0.28); nz=rng.normal(0,1,len(t)); return norm(lp(nz,900)*np.sin(np.pi*t/0.28)**3,0.5)
def whistle(d,f0=1400,f1=500):
    t=t_(d); f=f0+(f1-f0)*t/d; s=np.sin(2*np.pi*np.cumsum(f)/SR)*0.25+bp(rng.normal(0,1,len(t)),400,2500)
    return norm(s*np.clip(t/d*2,0,1)*env(len(t),.05,.15),0.5)
def waves(d):
    t=t_(d); nz=rng.normal(0,1,len(t)); return norm(lp(nz,700)*(0.5+0.5*np.sin(2*np.pi*0.25*t)**2)*env(len(t),.6,.8),0.35)
def sizzle(d):
    t=t_(d); nz=hp(rng.normal(0,1,len(t)),4000)*(rng.random(len(t))<0.3); return norm(nz*env(len(t),.1,.3),0.3)
def gull(d=.5):
    t=t_(d); f=1700-700*t/d+120*np.sin(2*np.pi*9*t); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**2
    return norm(bp(x,800,4000),0.3)
fx=np.zeros((N,2))
def put(x,t,g=1.0,pan=0.0):
    i=int(t*SR); x=x[:max(0,N-i)]; l=np.sqrt(0.5*(1-pan)); r=np.sqrt(0.5*(1+pan))
    fx[i:i+len(x),0]+=x*g*l*1.41; fx[i:i+len(x),1]+=x*g*r*1.41
put(whistle(2.3,1600,700),0.0,0.7); put(wind(2.3),0.0,0.9)
for k in range(5): put(whoosh(0.35),0.15+k*0.42,0.35,(-1)**k*0.5)
for a,b,g in [(2.25,4.75,.55),(16.0,20.1,.5),(41.9,46.1,.4),(8.6,9.8,.8),(11.7,14.2,.8),(9.8,11.7,.35)]: put(crackle(b-a),a,g)
put(whoosh(0.5),2.2,0.6); put(shimmer(1.2),3.0,0.45)
put(waves(2.4),4.75,0.6); put(gull(.5),5.2,.5,.6); put(gull(.45),6.1,.4,-.5)
put(whoosh(.4),7.0,.5); put(ding(1568),7.14,0.35); put(clank(),7.2,0.25)
put(boom(1.6),8.58,0.7); put(wind(1.9),9.8,.35); put(thump(40),10.73,0.8); put(hiss(1.5),9.8,.25)
put(boom(1.6),11.68,0.8); put(thump(45),12.47,0.7)
put(wind(1.8),14.2,0.6); put(boom(1.6),15.43,0.7); put(load(SFXD+'impact-boom.mp3'),15.43,0.35)
put(whoosh(0.45),17.95,0.5); put(shimmer(1.2),19.66,0.4)
put(wind(3.9),20.1,.3); put(crackle(3.9),20.1,.3); put(shimmer(1.0),20.64,.35); put(thump(60),22.43,0.6)
put(hiss(2.3),24.0,0.5); put(shimmer(1.6),25.3,0.5)
put(wind(4.8),26.35,0.7); put(whoosh(0.6),26.4,0.7)
for k in range(14): put(flap(),26.6+k*0.33,0.5,0.3*np.sin(k))
for k in range(7): put(flap(),28.9+k*0.32,0.5)
put(whoosh(0.8),31.05,0.7); put(wind(2.5),31.1,0.6)
put(sizzle(1.2),33.55,0.6)
for k in range(4): put(pop(500+k*90),33.7+k*0.28,0.4)
put(tear(1.3),34.75,0.6); put(whoosh(0.5),34.8,0.7)
put(whistle(1.3,1500,400),36.4,0.8); put(wind(1.3),36.4,0.7); put(splash(1.6),37.66,1.0); put(boom(1.6),37.66,0.5)
put(waves(7.5),38.4,0.7); put(bubbles(1.5),37.9,0.5)
put(pop(700),42.1,0.6); put(pop(950),43.9,0.6)
# ---- music: harp/lyre over pad, D minor (harmonic), 90 bpm ----
bpm=90; beat=60/bpm; mus=np.zeros((N,2))
def note(f,d,typ='pluck'):
    t=t_(d)
    if typ=='pluck': return (np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*2*f*t)*np.exp(-t*6)+0.15*np.sin(2*np.pi*3*f*t)*np.exp(-t*9))*np.exp(-t*2.6)*env(len(t),0.003,0.05)
    x=sum(np.sin(2*np.pi*f*dt*t+ph) for dt,ph in ((1,0),(1.004,1),(0.996,2),(2.0,0.5)))
    return lp(x,1200)*env(len(t),0.7,0.9)
m2f=lambda m:440*2**((m-69)/12)
prog=[[50,53,57],[46,50,53],[43,46,50],[45,49,52]]   # Dm Bb Gm A
def addm(x,t,g,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; mus[i:i+len(x),0]+=x*g*(1-pan*.5); mus[i:i+len(x),1]+=x*g*(1+pan*.5)
bar=4*beat; t=0.0; bi=0
while t<DUR:
    ch=prog[bi%4]; tense=33.5<=t<38.4; sad=38.4<=t<41.9
    for m in ch: addm(note(m2f(m),bar+0.9,'pad'),t,0.05)
    addm(note(m2f(ch[0]-12),bar+0.5,'pad'),t,0.07 if not tense else 0.1)
    arp=[ch[0]+12,ch[1]+12,ch[2]+12,ch[0]+24,ch[2]+12,ch[1]+12,ch[2]+12,ch[1]+24]
    for k,m in enumerate(arp):
        tt=t+k*beat/2
        if tt>=DUR: break
        if 33.5<=tt<38.4 or (sad and k%2): continue
        addm(note(m2f(m),1.2),tt,0.07 if tt>24 else 0.055,pan=(k%2-0.5))
    if 26.3<=t<33.5:
        for k in range(4): addm(thump(48)*0.8,t+k*beat,0.35)
    t+=bar; bi+=1
for tt in np.arange(33.6,37.6,beat/2): addm(thump(42),tt,0.25+0.1*(tt-33.6)/4.0)
mus=lp(mus.T,6000).T
vo,vsr=sf.read('/tmp/claude-0/hub/v2/vo.wav',dtype='float32')
if vsr!=SR: vo=load('/tmp/claude-0/hub/v2/vo.wav')
vo=vo[:N]; vo=np.pad(vo,(0,N-len(vo))); vo=vo/np.max(np.abs(vo))*0.85
W=int(0.05*SR); ve=np.sqrt(np.convolve(vo**2,np.ones(W)/W,'same')); act=(ve>0.02).astype(float)
act=np.convolve(act,np.ones(int(0.35*SR))/(0.35*SR),'same'); act=np.clip(act*3,0,1)
duck=1-0.72*act
mfin=mus*duck[:,None]*0.36; mfin*=env(N,0.3,1.5)[:,None]
mix=mfin+fx*0.5*(1-0.4*act)[:,None]+np.stack([vo,vo],1)
sf.write('/tmp/claude-0/hub/v2/audio/premix.wav',mix/np.max(np.abs(mix))*0.95,SR)
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
sm=act>0.9
print('voice',round(db(vo[sm]),1),'music under voice',round(db(mfin[sm,0]),1),'music gaps',round(db(mfin[(act<0.1)&(np.arange(N)>SR),0]),1),'fx under voice',round(db(fx[sm,0]*0.5),1))
