# compare 6 frames of final video with 6 reference stills: side-by-side sheet + measurements
import subprocess, numpy as np, json, colorsys
from PIL import Image, ImageDraw
R='/home/user/video-agent-skills/video-agent/.tmp/steal-ref3/'
ref=[R+f for f in ('s1.jpg','s13.jpg','s22.jpg','s40.jpg','s62.jpg','s88.jpg')]
TS=[3.4,7.8,12.9,17.0,29.8,40.0]
mine=[]
for t in TS:
    p=f'/tmp/claude-0/hub/v2/cmp_{t}.jpg'; subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i','/tmp/claude-0/hub/v2/final_v2.mp4','-frames:v','1',p]); mine.append(p)
def stats(p):
    a=np.asarray(Image.open(p).convert('RGB').resize((270,480)),float)/255
    a=a[int(480*.06):int(480*.68)]           # ignore caption / watermark band
    L=.2126*a[...,0]+.7152*a[...,1]+.0722*a[...,2]
    mx=a.max(-1); mn=a.min(-1); sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    hsv=np.array([colorsys.rgb_to_hsv(*px) for px in a[::6,::6].reshape(-1,3)])
    m=hsv[:,1]>.25; hues=(hsv[m,0]*12).astype(int)%12 if m.any() else np.array([0])
    names=['rouge','orange','jaune','vert-jaune','vert','vert','cyan','azur','bleu','violet','magenta','rose']
    dom=names[np.bincount(hues,minlength=12).argmax()]
    return dict(lum=round(L.mean(),3),contraste=round(np.percentile(L,95)-np.percentile(L,5),3),sat=round(sat.mean(),3),blanc_brule=round(float((L>.97).mean())*100,2),sombre=round(float((L<.12).mean())*100,1),dominante=dom)
w,h=300,533; S=Image.new('RGB',(w*6,h*2+70),'#111'); d=ImageDraw.Draw(S)
rows=[]
for i,(a,b) in enumerate(zip(ref,mine)):
    S.paste(Image.open(a).convert('RGB').resize((w,h)),(i*w,30)); S.paste(Image.open(b).convert('RGB').resize((w,h)),(i*w,h+70))
    sa,sb=stats(a),stats(b); rows.append((i+1,TS[i],sa,sb))
d.text((8,8),'REFERENCE @ech0.game',fill='#fff'); d.text((8,h+46),'ICARE v2 (Blender Eevee)',fill='#fff')
S.save('/tmp/claude-0/hub/v2/compare_v2.jpg',quality=86)
json.dump(rows,open('/tmp/claude-0/hub/v2/compare_v2.json','w'),indent=1,ensure_ascii=False)
for r in rows: print(r)
