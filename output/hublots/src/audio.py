# Procedural SFX + music bed + mix with VO (ducking). Output: audio/mix.wav
import numpy as np, json, subprocess, soundfile as sf
from scipy.signal import butter, sosfilt
SR=44100; DUR=46.5; N=int(DUR*SR); rng=np.random.default_rng(7)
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
# ---- timeline ----
fx=np.zeros((N,2))
def put(x,t,g=1.0,pan=0.0):
    i=int(t*SR); x=x[:max(0,N-i)]; l=np.sqrt(0.5*(1-pan)); r=np.sqrt(0.5*(1+pan))
    fx[i:i+len(x),0]+=x*g*l*1.41; fx[i:i+len(x),1]+=x*g*r*1.41
put(wind(2.35),0.0,0.8); put(crack(1.0),0.0,1.0,0.3); put(crack(0.8,0.5),0.45,0.9,0.4)
put(jet_pass(1.9),2.25,0.9,-0.2)
put(load(SFXD+'impact-boom.mp3'),4.24,0.9); put(boom(),4.26,0.8); put(tear(1.2),4.3,0.5)
put(applause(3.4),6.45,0.75)
put(jet_pass(2.3,up=True),7.65,0.7,0.3)
for i,tt in enumerate([10.48,10.62,10.76,10.90]): put(pop(800+i*120),tt,0.9,-0.4+i*0.27)
put(hiss(1.0),13.8,0.8)
put(squeak(0.85),15.05,0.7); put(hiss(0.6),16.2,0.5); put(squeak(0.65),16.95,0.6)
put(creak(1.2,120),19.4,0.7)
for tt in (20.95,21.33,21.72): put(whoosh(0.4),tt,0.7)
put(creak(1.6,210),22.1,0.6)
for k in range(9): put(tick(),24.3+k*0.19,0.6+0.04*k, 0.2)
put(crack(0.5,0.3),25.6,0.6)
put(crack(0.7,0.9),26.0,0.7); put(tear(1.3),26.85,0.9); put(boom(1.4),26.87,0.8)
for k in range(6): put(clank(),28.3+k*0.36,0.6)
put(splash(1.6),30.3,0.9)
put(bubbles(2.5),30.9,0.8)
for k in range(5): put(thump(),31.0+k*0.449,0.6)
put(thump(45),33.42,1.0); put(crack(0.5,0.25),33.45,0.3)
put(crack(0.6,0.6),35.0,0.6); put(pop(500),36.06,0.7)
put(shimmer(1.2),38.6,0.8); put(shimmer(1.0),39.75,0.5)
put(pop(1200),40.76,0.7)
put(ding(),41.85,1.0)
put(pop(700),43.35,0.7); put(pop(950),43.75,0.7)
# ---- music bed: soft pad + plucked arpeggio, 84 bpm ----
bpm=84; beat=60/bpm; mus=np.zeros((N,2))
def note(f,d,typ='pluck'):
    t=t_(d)
    if typ=='pluck': return (np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)+0.1*np.sin(2*np.pi*3*f*t))*np.exp(-t*3.2)*env(len(t),0.005,0.05)
    x=sum(np.sin(2*np.pi*f*dt*t+ph) for dt,ph in ((1,0),(1.003,1),(0.997,2),(2.0,0.5)))
    return lp(x,1500)*env(len(t),0.6,0.8)
m2f=lambda m:440*2**((m-69)/12)
prog_dark=[[50,53,57],[46,50,53],[48,52,55],[45,49,52]]      # Dm Bb C A
prog_light=[[53,57,60],[50,53,57],[46,50,53],[48,52,55]]     # F Dm Bb C
def addm(x,t,g,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; mus[i:i+len(x),0]+=x*g*(1-pan*.5); mus[i:i+len(x),1]+=x*g*(1+pan*.5)
bar=4*beat; t=0.0; bi=0
while t<DUR:
    light = t>=6.3; prog=prog_light if light else prog_dark; ch=prog[bi%4]
    suspense = 23.8<=t<28.1 or 4.25<=t<5.6
    for m in ch: addm(note(m2f(m),bar+0.8,'pad'),t,0.05 if not suspense else 0.035)
    addm(note(m2f(ch[0]-12),bar,'pad'),t,0.06)
    if not suspense and t>0.0:
        arp=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[0]+24,ch[2]+12,ch[1]+12,ch[2]+12]
        for k,m in enumerate(arp):
            tt=t+k*beat/2
            if tt<DUR and not (4.25<=tt<5.6) and not (23.8<=tt<28.1): addm(note(m2f(m),0.9),tt,0.06 if light else 0.04,pan=(k%2-0.5))
    t+=bar; bi+=1
mus=lp(mus.T,6000).T
# ---- VO + ducking ----
vo,vsr=sf.read('/tmp/claude-0/hub/proj/vo.wav',dtype='float32')
if vsr!=SR: 
    vo=load('/tmp/claude-0/hub/proj/vo.wav')
vo=vo[:N]; vo=np.pad(vo,(0,N-len(vo)))
vo=vo/np.max(np.abs(vo))*0.85
W=int(0.05*SR); ve=np.sqrt(np.convolve(vo**2,np.ones(W)/W,'same')); act=(ve>0.02).astype(float)
act=np.convolve(act,np.ones(int(0.35*SR))/(0.35*SR),'same'); act=np.clip(act*3,0,1)
duck=1-0.75*act  # ~ -12 dB under voice
mfin=mus*duck[:,None]*0.42; mfin*= env(N,0.4,1.8)[:,None]
mix=mfin*1.0+fx*0.55*(1-0.35*act)[:,None]+np.stack([vo,vo],1)*1.0
sf.write('/tmp/claude-0/hub/proj/audio/premix.wav',mix/np.max(np.abs(mix))*0.95,SR)
print('ok',N/SR)
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
sm=act>0.9
print('voice',round(db(vo[sm]),1),'music under voice',round(db(mfin[sm,0]),1),'music in gaps',round(db(mfin[(act<0.1)&(np.arange(N)>SR)&(np.arange(N)<43*SR),0]),1),'fx under voice',round(db(fx[sm,0]*0.55),1))
