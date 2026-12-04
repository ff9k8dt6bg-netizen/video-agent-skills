import sys,glob
from PIL import Image, ImageDraw, ImageFont
fs=sorted(glob.glob(sys.argv[1]+'/*.jpg')); cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
tw,th=270,480; rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*tw,rows*(th+30)),'#222'); d=ImageDraw.Draw(S)
for i,p in enumerate(fs):
    im=Image.open(p).resize((tw,th)); x,y=(i%cols)*tw,(i//cols)*(th+30); S.paste(im,(x,y+30)); d.text((x+6,y+8),p.split('/')[-1][1:-4]+'s',fill='#fff')
S.save(sys.argv[2],quality=88)
