import json,sys,os
D=os.environ.get('OUT','/tmp/verif')
from PIL import Image,ImageDraw,ImageFont
R=json.load(open(D+'/_v.json'))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
CW,CH=560,300;cols=3;rows=(len(R)+cols-1)//cols
S=Image.new('RGB',(CW*cols,CH*rows),'white');d=ImageDraw.Draw(S)
for i,r in enumerate(R):
  im=Image.open(r['f']).convert('RGB');x0=(i%cols)*CW;y0=(i//cols)*CH
  dr=ImageDraw.Draw(im)
  if r['s']:
    sx,sy=r['s'];dr.ellipse([sx-30,sy-30,sx+30,sy+30],outline=(255,0,255),width=8)
  lum=im.crop((0,1000,330,1440)).resize((165,220));full=im.resize((124,220))
  S.paste(lum,(x0+4,y0+4));S.paste(full,(x0+172,y0+4))
  txt=f"t={r['t']}s  regard={r['cue'][1]}  bras={r['cue'][2]}"
  d.text((x0+302,y0+6),f"t={r['t']}s",fill='black',font=F)
  d.text((x0+302,y0+28),f"regard: {r['cue'][1]}",fill='purple',font=F)
  d.text((x0+302,y0+50),f"bras: {r['cue'][2]}",fill='purple',font=F)
  import textwrap
  for k,l in enumerate(textwrap.wrap(r['card'] or r['cap'],30)[:6]):d.text((x0+302,y0+80+k*20),l,fill=(20,20,60),font=F)
  d.rectangle([x0,y0,x0+CW-1,y0+CH-1],outline=(200,200,200))
S.save(sys.argv[1],quality=85)
