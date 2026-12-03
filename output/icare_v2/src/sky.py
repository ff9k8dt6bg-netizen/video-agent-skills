# Painted skies (equirect 4096x2048): gradient + brushy clouds + sun glow
import numpy as np, sys
from PIL import Image, ImageFilter, ImageDraw
W,H=4096,2048
def hexc(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def sky(name,stops,sun=None,clouds=(0,'#ffffff','#bbbbbb'),seed=1):
    r=np.random.default_rng(seed); y=np.linspace(0,1,H)[:,None]
    img=np.zeros((H,W,3))
    pos=[s[0] for s in stops]; cols=[hexc(s[1]) for s in stops]
    for c in range(3): img[...,c]=np.interp(y,pos,[k[c] for k in cols])
    # brush grain
    img+=np.repeat(np.repeat(r.normal(0,2.0,(H//16,W//16,3)),16,0),16,1)[:H,:W]
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8))
    n,cl,cs=clouds
    if n:
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
        for i in range(n):
            cx=r.uniform(0,W); cy=r.uniform(.30,.48)*H; s=r.uniform(.6,1.6)
            for k in range(14):
                ox=r.normal(0,90*s); oy=r.normal(0,14*s); rw=r.uniform(40,110)*s; rh=rw*r.uniform(.35,.55)
                col=hexc(cs) if oy>4 else hexc(cl)
                al=r.integers(150,235)
                for sh in (-W,0,W): d.ellipse([cx+ox-rw+sh,cy+oy-rh,cx+ox+rw+sh,cy+oy+rh],fill=tuple(int(v) for v in col)+(al,))
        lay=lay.filter(ImageFilter.GaussianBlur(3)); im=Image.alpha_composite(im.convert('RGBA'),lay).convert('RGB')
    if sun:
        sx,sy,sc,rad=sun; a=np.array(im,float); yy,xx=np.mgrid[0:H,0:W]; d2=np.sqrt((xx-sx*W)**2+((yy-sy*H)*1.0)**2)
        g=np.exp(-(d2/rad)**2)[...,None]; g2=np.exp(-(d2/(rad*5))**2)[...,None]*.5
        a=a*(1-g)+hexc(sc)*g; a=a+(hexc(sc)-a)*g2*.6; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    a=np.array(im,float)
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'/tmp/claude-0/hub/v2/tex/sky_{name}.png')
sky('day',[(0,'#1f4f9e'),(.38,'#4f86cf'),(.49,'#f2c08e'),(.5,'#d8a07a'),(1,'#20304a')],sun=(.75,.33,'#fff3d0',38),clouds=(40,'#fff4e6','#c8a8b8'),seed=1)
sky('dawn',[(0,'#2a2460'),(.3,'#7a4a8e'),(.46,'#f08a7a'),(.5,'#ffc08a'),(1,'#201830')],sun=(.75,.495,'#ffd890',30),clouds=(30,'#ffb0a0','#7a5080'),seed=2)
sky('gold',[(0,'#3a5fa8'),(.3,'#c8885a'),(.46,'#ffb050'),(.5,'#ffd090'),(1,'#5a3a20')],sun=(.75,.30,'#fff8e0',60),clouds=(60,'#ffe0b0','#d08a50'),seed=3)
sky('sunset',[(0,'#1c1a4a'),(.3,'#6a2a6a'),(.45,'#e0506a'),(.5,'#ffa050'),(1,'#1a1030')],sun=(.75,.485,'#ffe0a0',34),clouds=(28,'#ff9a7a','#5a2a5a'),seed=4)
sky('night',[(0,'#050818'),(.35,'#0e1c48'),(.5,'#22386e'),(1,'#05070f')],sun=(.75,.3,'#eef4ff',14),clouds=(18,'#3a4a7a','#1a2448'),seed=5)
print('ok')
