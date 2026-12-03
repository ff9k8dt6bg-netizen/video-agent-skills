# Shot list (22 shots) synced to vo.json word times. Pure data + small extras; used by make_sprites.py and render_shot.py
import math
END=46.1
# (id, start, end, location, emotion/action note)
CUTS=[0,2.25,4.75,7.05,8.6,9.8,11.7,14.2,16.0,18.0,20.1,22.45,24.0,26.35,27.6,28.9,31.1,33.55,34.75,36.4,38.4,41.9,END]
def lerp3(a,b,u): return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def add(a,b): return tuple(x+y for x,y in zip(a,b))

RIM={'L1':'#ffb070','L2':'#7fa0ff','L3':'#ffd090','L4':'#6fd0ff','L4s':'#ff6aa0','L5':'#3ad0d0','L8':'#ffcc60','L9':'#ffb070','L10':'#80c8ff','L11':'#6a8cff'}
TINT={'L1':'#fff6ee','L2':'#ffd9b8','L3':'#fff1e0','L4':'#ffe9d0','L4s':'#ffc4a8','L5':'#ffb9a6','L8':'#f6cfd8','L9':'#eef3ff','L10':'#ffe2b8','L11':'#ffb4a6'}

# characters: dict(k, path=[(u,pos),...], h, spec={...static}, fn=lambda t,u: {...dynamic}, lips=bool, box=bool)
S=[
 dict(n=1,loc='L1',lens=30,dof=(2.0,'I'),cam=[(0,(1.2,36.8,24.2),(0,40,20.3)),(1,(1.2,37.0,16.4),(0,40,12.4))],
      chars=[dict(id='I',k='icare',h=1.5,box=True,path=[(0,(0,40,20)),(1,(0,40,12))],spec=dict(pose='chute',expr='peur',wings=dict(lost=.7,flap=1.4),gaze=[0,-1]),fn=lambda t,u:dict(spin=170+25*math.sin(t*2.2)))],
      extras=[('feathers',dict(c=(0,40,17),n=18,spread=1.6,rise=4.0))]),
 dict(n=2,loc='L2',lens=32,dof=(2.2,'D'),cam=[(0,(-3.0,-3.6,1.0),(-0.6,1.2,1.25)),(1,(-2.4,-2.5,1.05),(-0.6,1.2,1.25))],
      chars=[dict(id='D',k='dedale',path=[(0,(-0.6,1.2,0))],spec=dict(pose='bras_leves',expr='joie',wings=dict(flap=.35),gaze=[.3,-.2]))]),
 dict(n=3,loc='L3',lens=38,dof=(4.0,'D'),cam=[(0,(-1.0,5.4,1.1),(-6.2,-1.0,1.5)),(1,(-0.6,5.2,1.1),(-4.6,-1.0,1.5))],
      chars=[dict(id='D',k='dedale',path=[(0,(-5.0,0.9,.5)),(1,(-3.4,0.9,.5))],spec=dict(pose='marche',expr='joie',gaze=[.6,0]))]),
 dict(n=4,loc='L4',lens=45,dof=(1.8,'D'),cam=[(0,(2.7,2.8,1.55),(0.8,5.2,1.35)),(1,(2.3,3.3,1.55),(0.8,5.2,1.35))],
      chars=[dict(id='D',k='dedale',path=[(0,(0.8,5.2,0))],spec=dict(pose='repos',expr='malice',prop='scroll',arms=[14,8,70,60],gaze=[-.6,0],headTilt=-6))]),
 dict(n=5,loc='L5',lens=30,dof=(4.0,'M'),cam=[(0,(-3.6,1.2,1.4),(0,6.7,1.3)),(1,(-3.1,1.7,1.4),(0,6.7,1.3))],
      chars=[dict(id='M',k='minos',h=1.85,path=[(0,(0,6.7,0))],spec=dict(pose='repos',expr='malice',gaze=[-.7,0]))]),
 dict(n=6,loc='L6',lens=30,topdown=[(0,(0,0,40),0),(1,(0,0,24),35)]),
 dict(n=7,loc='L5',lens=30,dof=(2.4,'M'),cam=[(0,(0.15,3.5,0.55),(0,6.5,1.55)),(1,(0.1,4.3,0.6),(0,6.5,1.55))],
      chars=[dict(id='M',k='minos',h=1.85,lips=True,path=[(0,(0,6.5,0))],spec=dict(pose='pointer',expr='colere',gaze=[0,.1]))]),
 dict(n=8,loc='L7',lens=35,cam=[(0,(-20,-26,8),(0,0,12)),(1,(-19,-25,19),(0,0,19))],chars=[]),
 dict(n=9,loc='L2',lens=30,dof=(3.0,'D'),cam=[(0,(3.6,-3.4,3.4),(0.7,0.4,0.6)),(1,(3.1,-3.8,3.0),(0.7,0.4,0.6))],
      chars=[dict(id='D',k='dedale',path=[(0,(0.2,0.6,0))],spec=dict(pose='assis',expr='triste',gaze=[.6,.3])),
             dict(id='I',k='icare',h=1.45,path=[(0,(1.3,0.3,0))],spec=dict(pose='assis',expr='triste',flip=True,gaze=[-.5,.4]))]),
 dict(n=10,loc='L2',lens=42,dof=(1.8,'D'),cam=[(0,(1.6,-1.2,1.75),(-1.2,1.4,1.4)),(1,(1.3,-0.8,1.7),(-1.2,1.4,1.4))],
      chars=[dict(id='D',k='dedale',path=[(0,(-1.2,1.4,0))],spec=dict(pose='travail',expr='concentre',prop='feather',gaze=[-.3,.9],headTilt=-8),fn=lambda t,u:dict(arms=[70+8*math.sin(t*9),70,80+10*math.cos(t*8),80]))]),
 dict(n=11,loc='L8',lens=40,dof=(2.2,'D'),cam=[(0,(-4.0,-1.4,25.0),(-0.6,0.4,24.9)),(1,(-3.5,-0.8,24.9),(-0.6,0.4,24.9))],
      chars=[dict(id='D',k='dedale',path=[(0,(-0.6,0.4,23.85))],spec=dict(pose='travail',expr='concentre',prop='feather',gaze=[.4,.8],headTilt=6))],
      extras=[('waxpot',dict(c=(0.15,0.2,23.85))),('feathers_float',dict(c=(-0.6,0.4,25.0)))]),
 dict(n=12,loc='L8',lens=34,dof=(2.6,'D'),cam=[(0,(0.7,-3.7,24.85),(-0.1,0.8,24.95)),(1,(0.55,-3.1,24.85),(-0.1,0.8,24.95))],
      chars=[dict(id='D',k='dedale',lips=True,path=[(0,(-0.8,0.6,23.85))],spec=dict(pose='doigt_leve',expr='colere',gaze=[.7,0])),
             dict(id='I',k='icare',h=1.45,path=[(0,(0.8,0.9,23.85))],spec=dict(pose='repos',expr='inquiet',flip=True,gaze=[-.7,-.2]))]),
 dict(n=13,loc='L10',lens=30,cam=[(0,(0,0,26),(0,100,62)),(1,(0,1,27),(0,100,96))],
      chars=[dict(id='I',k='icare',h=1.5,path=[(0,(0.8,14,31)),(1,(0.8,19,37))],spec=dict(pose='vol',expr='joie',wings=dict(flap=1.2)),shadow=False)]),
 dict(n=14,loc='L8',lens=30,dof=None,cam=[(0,(-2.6,-3.4,25.2),(0,1,25.0)),(1,(-4.0,-4.8,26.6),(0,6,26.6))],
      chars=[dict(id='D',k='dedale',box=True,path=[(0,(-0.6,0.5,23.85)),(.25,(-0.7,1.4,24.4)),(1,(-1.5,8,26.8))],spec=dict(pose='vol',expr='joie',wings=dict(flap=1.0)),shadow=False),
             dict(id='I',k='icare',h=1.45,box=True,path=[(0,(0.7,0.8,23.85)),(.2,(0.8,1.6,24.6)),(1,(1.6,9,28.0))],spec=dict(pose='vol',expr='rire',wings=dict(flap=1.3,ph=1)),shadow=False)]),
 dict(n=15,loc='L9',lens=32,cam=[(0,(-8,54,25),(-1,61,20.5)),(1,(-5,57,25.5),(-1,67,21))],
      chars=[dict(id='D',k='dedale',box=True,path=[(0,(-2,60,20)),(1,(-2,66,20.5))],spec=dict(pose='vol',expr='joie',wings=dict(flap=1.0)),shadow=False),
             dict(id='I',k='icare',h=1.45,box=True,path=[(0,(0.2,61,21)),(1,(0.2,67.5,21.8))],spec=dict(pose='vol',expr='rire',wings=dict(flap=1.3,ph=2)),shadow=False)]),
 dict(n=16,loc='L9',lens=36,dof=(2.0,'I'),follow=True,cam=[(0,(-2.2,-2.6,0.6),(0,0,1.0)),(1,(-2.0,-2.4,0.7),(0,0,1.0))],
      chars=[dict(id='I',k='icare',h=1.5,box=True,path=[(0,(0,80,30)),(1,(0,87,30.6))],spec=dict(pose='vol',expr='rire',wings=dict(flap=1.3),wind=2.5),fn=lambda t,u:dict(spin=-8+3*math.sin(t*2)),shadow=False)],
      extras=[('near_clouds',dict(y0=80,y1=90,z=30))]),
 dict(n=17,loc='L10',lens=30,dof=None,cam=[(0,(2.2,30,25.6),(0,40,31)),(1,(2.2,32.5,26.6),(0,46,38))],
      chars=[dict(id='I',k='icare',h=1.5,box=True,path=[(0,(0,40,30)),(1,(0,46,37))],spec=dict(pose='vol',expr='rire',wings=dict(flap=1.4),gaze=[0,-1]),shadow=False),
             dict(id='D',k='dedale',box=True,path=[(0,(-1.6,37,26.4)),(1,(-1.6,41,27.2))],spec=dict(pose='vol',expr='inquiet',wings=dict(flap=1.0),gaze=[.2,-1]),shadow=False)]),
 dict(n=18,loc='L10',lens=45,dof=(1.6,'I'),follow=True,shake=.025,cam=[(0,(2.1,-1.0,0.9),(0,0,1.0)),(1,(1.9,-0.85,0.95),(0,0,1.0))],
      chars=[dict(id='I',k='icare',h=1.5,box=True,path=[(0,(0,50,40)),(1,(0,50.5,40.4))],spec=dict(pose='vol',expr='inquiet',wings=dict(flap=.3,drip=1),gaze=[-.8,-.3]),shadow=False)]),
 dict(n=19,loc='L1',lens=34,dof=(2.0,'I'),follow=True,shake=.04,cam=[(0,(2.4,-4.0,0.6),(0,0,0.9)),(1,(3.0,-5.0,0.8),(0,0,0.9))],
      chars=[dict(id='I',k='icare',h=1.5,box=True,path=[(0,(0,40,20)),(1,(0,40.5,18.8))],spec=dict(pose='chute',expr='peur',gaze=[0,-.5]),fn=lambda t,u:dict(wings=dict(lost=min(1,u*1.5),flap=1.6),spin=12*math.sin(t*5)),shadow=False)],
      extras=[('feathers',dict(c=(0,40,20.4),n=22,spread=.4,burst=3.5))]),
 dict(n=20,loc='L11',lens=34,cam=[(0,(-11,25,4.0),(0,30,9)),(1,(-11,27,2.2),(0,30,1.4))],
      chars=[dict(id='I',k='icare',h=1.5,box=True,path=[(0,(0,30,14)),(.65,(0,30,0.1)),(.66,(0,30,-3))],spec=dict(pose='chute',expr='peur',wings=dict(lost=1)),fn=lambda t,u:dict(spin=180+u*120),shadow=False)],
      extras=[('splash',dict(c=(0,30,0),at=.65))]),
 dict(n=21,loc='L11',lens=30,dof=(5.0,None),cam=[(0,(0,-4,0.6),(0,40,2.2)),(1,(0,-0.5,0.7),(0,40,2.4))],
      chars=[dict(id='D',k='dedale',box=True,path=[(0,(-2.5,9,4)),(1,(-1.5,9.5,4.3))],spec=dict(pose='vol',expr='triste',wings=dict(flap=.6),gaze=[.4,1]),shadow=False)]),
 dict(n=22,loc='L4s',lens=40,dof=(1.8,'D'),cam=[(0,(-2.3,2.5,1.6),(-0.5,5.0,1.35)),(1,(-1.9,3.0,1.55),(-0.5,5.0,1.35))],
      chars=[dict(id='D',k='dedale',lips=True,path=[(0,(-0.5,5.0,0))],spec=dict(pose='pointer',expr='joie',gaze=[-.7,0]),fn=lambda t,u:dict(arms=[14,8,60+20*min(1,u*3),-10]))]),
]
for i,s in enumerate(S): s['s']=CUTS[i]; s['e']=CUTS[i+1]
def path_at(path,u):
    if len(path)==1: return path[0][1]
    for (u0,p0),(u1,p1) in zip(path,path[1:]):
        if u<=u1: return lerp3(p0,p1,(u-u0)/max(1e-6,u1-u0))
    return path[-1][1]
