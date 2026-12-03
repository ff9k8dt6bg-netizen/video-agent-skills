# 11 locations (Minoan Crete). Each builder returns a dict of anchors. Camera generally looks toward +Y.
from lib import *

def sea_plane(col1='#06203a',col2='#1a5a7a',size=1600,z=0):
    return plane((0,300,z),size,size,M_water(col1,col2))
def islands(seed=1,n=6,dist=(120,400),col=('#5a4a3a','#8a7a5a'),spread=500):
    r=random.Random(seed); m=M_stone(col[0],col[1],1,False)
    for i in range(n):
        y=r.uniform(*dist); x=r.uniform(-spread,spread)*(.3+y/dist[1]); s=r.uniform(12,40)
        rock((x,y,-s*.25),s,m,seed=i,scale=(1.6,1,.45))
def clouds(n,zr,yr,xr,seed=2,col='#fff4e6',emit=.25,scale=1.0):
    r=random.Random(seed); m=M_flat(col,.9,emis=col,es=emit)
    for i in range(n):
        c=(r.uniform(*xr),r.uniform(*yr),r.uniform(*zr)); s=r.uniform(2,5)*scale
        for k in range(5): sphere((c[0]+(k-2)*s*.9+r.uniform(-.5,.5)*s,c[1]+r.uniform(-.4,.4)*s,c[2]+r.uniform(0,.5)*s),s*r.uniform(.6,1.0),m,sub=2,scale=(1,1,.75))

# L1 / L9 / L10 : open sky over the Aegean
def L_sky(kind='day'):
    if kind=='day':   world_sky('day',1.0,0); sun((60,0,170),'#fff0d8',2.4)
    if kind=='aegean':world_sky('day',.9,math.radians(80)); sun((55,0,160),'#ffe8c8',3.2)
    if kind=='gold':  world_sky('gold',1.1,math.radians(90)); sun((25,0,180),'#ffc070',4.5)
    sea_plane('#061a33','#145a80' if kind!='gold' else '#3a5a6a')
    islands(seed=3 if kind=='aegean' else 7,n=9 if kind=='aegean' else 5,dist=(60,380) if kind=='aegean' else (200,500))
    if kind=='gold':
        sphere((0,320,235),18,M_emit('#ffe6b0',3.2),sub=3); sphere((0,322,235),55,M_glowfade('#ffb050',2,.1),sub=4)
    if kind=='gold': clouds(40,(18,24),(20,160),(-60,60),seed=5,col='#ffd6a0',emit=.5,scale=1.6)
    else: clouds(26,(28,60),(10,260),(-90,90),seed=4,col='#fff0e0',emit=.35)
    return {}

# L2 : workshop inside the tower, night (amber dominant, blue moonbeam accent)
def L_workshop():
    world_color('#0a1026',1.2)
    point((-1,-.5,3.2),'#ff9a50',350,1.5)
    stone=M_stone('#5a4a3a','#9a8466',2.2); wood=M_wood('#3a2212','#7a4a26',3)
    plane((0,0,0),14,14,M_planks())
    box((-3.3,6,4),(7.4,.6,8),stone); box((5.3,6,4),(3.4,.6,8),stone); box((2.4,6,1.5),(2.4,.6,3),stone); box((2.4,6,6.4),(2.4,.6,3.2),stone)
    box((-6.5,0,4),(.6,14,8),stone); box((6.5,0,4),(.6,14,8),stone); box((0,0,7.9),(14,14,.4),M_wood('#1a0e06','#3a2210',2))
    for x in (-5,-1.5,2,5.5): box((x,2,7.5),(.35,12,.4),wood)
    plane((2.4,7.5,4.2),6,6,M_emit('#1a2c66',1.0),rot=(math.radians(90),0,0)); sphere((3,7.2,5.0),.35,M_emit('#eef3ff',12))
    box((2.4,5.75,4.2),(.12,.12,2.2),wood); box((2.4,5.75,4.2),(2.4,.12,.12),wood)
    s=spot((4.2,11,8.5),(.6,-1.5,0),'#8fb0ff',9000,size=24,blend=.25); s.data.shadow_soft_size=.15
    beam=cyl((1.5,3.0,2.6),.9,7.2,M_glowfade('#6f8fff',2.2,.06),v=16,r2=1.6); look(beam,(4.2,11,8.5)); beam.rotation_euler.rotate_axis('X',math.radians(90))
    box((-.8,3.0,1.4),(4.4,1.9,.16),wood)
    for x,y in ((-2.8,2.2),(1.2,2.2),(-2.8,3.8),(1.2,3.8)): box((x,y,.7),(.16,.16,1.4),wood)
    fm=M_flat('#efe4cc',.7)
    for sd in (-1,1):
        for i in range(9): f=sphere((-.8+sd*(.3+i*.17),2.9-i*.03,1.52),1,fm,sub=1,scale=(.07,.32-.01*i,.015)); f.rotation_euler.z=sd*(.3+i*.12)
    pot=cyl((.9,3.1,1.6),.22,.2,M_stone('#8a4a22','#b86a32',5,False),v=16); cyl((.9,3.1,1.71),.2,.03,M_flat('#f0cc70',.3,emis='#f0b040',es=.4),v=16)
    for x,y in ((1.4,3.4),(-2.6,3.4),(-2.2,2.4)):
        cyl((x,y,1.55),.12,.1,M_stone('#8a4a22','#c87a42',6,False),v=12); flame((x,y,1.6),.18,'#ffa040',160)
    for z in (2.2,3.4): box((-6.0,2.5,z),(.6,4,.1),wood)
    for i in range(6): pithos(-5.6+(i%2)*.0,1.0+i*.65,.55) if i<3 else cyl((-6.0,1.2+i*.6,3.55),.1,.45,M_flat('#e9dcbc'),rot=(math.radians(90),0,0))
    labrys(-4.0,5.65,4.6,.6)
    motes((1.2,3,2.6),(1.2,2.5,1.8),70,'#cfdcff',.012,10,seed=3)
    return {'D':(-1.2,1.3,0),'I':(1.3,1.0,0),'moon':(1.0,1.2,0)}

# L3 : Minoan harbour (Amnissos) with Mount Ida behind
def L_port():
    world_sky('day',1.0,math.radians(100)); sun((45,0,140),'#ffe6c0',3.8)
    sea_plane('#06304a','#1c7a8e')
    quay=M_stone('#7a6a52','#b8a27e',1.6); box((0,-2,-.5),(60,10,2.0),quay)
    plast=[M_plaster('#e8d4a8','#a8885a'),M_plaster('#d9a86a','#9a6a3a'),M_plaster('#f0e6d0','#b8a888')]
    r=random.Random(5)
    for i in range(14):
        x=-26+i*4+r.uniform(-1,1); y=-6-r.uniform(0,5); h=r.uniform(2.5,5); w=r.uniform(2.6,3.6)
        box((x,y,.5+h/2),(w,3,h),plast[i%3])
        for k in range(2): box((x-w/4+k*w/2,y+1.52,.5+h*.6),(.5,.06,.7),M_flat('#7a1a12'))
        if i%3==0: horns(x,y,.5+h,.5)
    rock((10,-150,-4),30,M_stone('#3a4a5a','#5a6a7a',1,False),seed=9,scale=(3,1,.55))   # Mount Ida mass
    for i in range(3):
        x=-6+i*9; hull=box((x,9+i*4,.3),(5,1.4,.9),M_wood('#4a2a14','#7a4a24',2)); cyl((x,9+i*4,3),.08,5,M_wood());
        sail=plane((x,9+i*4+.1,3.4),3.4,3.0,M_plaster('#e8c88a','#c89a5a'),rot=(math.radians(90),0,0))
    for i in range(6): olive(-24+i*9,-11,.9,seed=i)
    cypress(14,-10,1.2); cypress(18,-12,1.4)
    labrys(-2,-3.2,1.2,.5)
    for i in range(10): pithos(-8+i*1.1,-3.5,.6)
    return {'D':(-4,1.5,.5)}

# L4 : Knossos central court with red Minoan columns + dolphin fresco ; 'sunset' variant for CTA
def L_knossos(variant='day'):
    if variant=='day': world_sky('day',1.0,math.radians(60)); sun((50,0,210),'#ffe2b8',3.6)
    else: world_sky('sunset',1.0,math.radians(95)); sun((12,0,180),'#ff9a5a',4.0)
    pave=M_stone('#8a7656','#c8b088',1.2,True,'#5a4a36'); plane((0,6,0),60,60,pave)
    wall=M_plaster('#e2c890','#a8844e')
    box((0,12,2.8),(24,1,5.6),wall); box((-11,4,2.8),(1,16,5.6),wall)
    fr=M_image(fresco_img('dolphins',TEX+'fresco_dolphins.png'),.9,.15); plane((2,11.45,2.6),8,4,fr,rot=(math.radians(90),0,0))
    for i in range(5): minoan_column(-7+i*3.0,9.2,4.2)
    box((0,9.2,4.75),(16,1.4,.5),M_flat('#2a1a14',.6)); box((0,9.2,5.1),(16,1.6,.2),M_flat('#9c1e14',.6))
    for x in (-6,-2,2,6): horns(x,12,5.6,.7)
    for x in (-9.6,9.6): olive(x,1,.9,seed=int(x))
    pithos(-8,6,.9); pithos(-7,6.8,.7); pithos(7.5,7,.8)
    for x in (-3.2,3.2): cyl((x,7.6,.5),.25,.25,M_stone('#8a4a22','#c87a42',6,False)); flame((x,7.6,.65),.25,'#ff9a40',80)
    rock((0,140,-6),60,M_stone('#4a4a3a','#7a7a5a',1,False),seed=4,scale=(2.6,1,.9))
    motes((0,5,2),(6,4,2),40,'#ffd8a0',.015,6,seed=8)
    return {'D':(1.2,4.5,0)}

# L5 : Throne room of Knossos (deep red dominant, turquoise griffin accent)
def L_throne():
    world_color('#0a0404',.2)
    plane((0,4,0),24,24,M_stone('#6a5a48','#a89276',1.5,True,'#3a2e24'))
    wall=M_plaster('#9a2a1e','#5a140e',3); box((0,8.5,3),(14,.6,6),wall); box((-6,4,3),(.6,10,6),wall); box((6,4,3),(.6,10,6),wall)
    gr=M_image(fresco_img('griffins',TEX+'fresco_griffins.png'),.9,.25); plane((0,8.15,2.6),9,4.5,gr,rot=(math.radians(90),0,0))
    alab=M_stone('#cfc2a8','#efe6d4',3,False)
    box((0,7.4,.35),(1.4,1.0,.7),alab);
    bpy.ops.mesh.primitive_cylinder_add(radius=.75,depth=.25,location=(0,7.95,1.6),rotation=(math.radians(90),0,0),vertices=24); b=bpy.context.object; b.scale=(1,1.6,1); b.data.materials.append(alab)
    for sd in (-1,1): box((sd*3.5,7.6,.3),(4.4,.8,.6),alab)
    box((0,2.5,.08),(3,3,.16),M_stone('#4a3a2a','#6a5a48',2))     # lustral basin edge
    for x in (-3,3):
        cyl((x,5.0,.6),.22,1.2,M_flat('#2a1a10',.4,.6),v=10); cyl((x,5.0,1.25),.45,.2,M_flat('#d8a040',.3,.8),v=16); flame((x,5.0,1.35),.45,'#ff8a3a',220)
    for x in (-4.5,4.5): minoan_column(x,3,4.6,col='#7a1410')
    motes((0,5,2.5),(4,3,2.5),60,'#ffa050',.014,10,seed=4,drift=(0,0,.01))
    return {'M':(0,6.6,0)}

# L6 : the Labyrinth seen from above (night, green-grey dominant, torch accent)
def L_labyrinth(n=13,cell=2.0):
    world_color('#0a1a20',1.0)
    sun((55,0,30),'#7aa0c0',2.2)
    r=random.Random(11); walls={}
    for i in range(n+1):
        for j in range(n): walls[('h',i,j)]=1; walls[('v',j,i)]=1
    seen=set(); stack=[(0,0)]; seen.add((0,0)); path=[]
    while stack:
        x,y=stack[-1]; nb=[(dx,dy) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+dx<n and 0<=y+dy<n and (x+dx,y+dy) not in seen]
        if not nb: stack.pop(); continue
        dx,dy=r.choice(nb); nx,ny=x+dx,y+dy
        if dx==1: walls[('v',x+1,y)]=0
        if dx==-1: walls[('v',x,y)]=0
        if dy==1: walls[('h',y+1,x)]=0
        if dy==-1: walls[('h',y,x)]=0
        seen.add((nx,ny)); stack.append((nx,ny)); path.append((nx,ny))
    st=M_stone('#3a4a40','#7a8a76',3,True,'#1a201a'); off=-n*cell/2
    plane((0,0,0),n*cell+8,n*cell+8,M_stone('#2a3028','#4a5a48',2,False))
    for (k,a,b),v in walls.items():
        if not v: continue
        if k=='h': box((off+b*cell+cell/2,off+a*cell,1.0),(cell+.3,.3,2.0),st)
        else: box((off+a*cell,off+b*cell+cell/2,1.0),(.3,cell+.3,2.0),st)
    for (x,y) in path[::9][:14]: flame((off+x*cell+cell/2,off+y*cell+cell/2,.2),.3,'#ff8a30',400)
    motes((0,0,1.5),(n,n,1),80,'#ffb060',.03,8,seed=2,drift=(0,0,.004))
    return {'size':n*cell}

# L7 / L8 : tower on a Cretan cliff (night) / its roof at dawn
def L_tower(kind='night'):
    if kind=='night': world_sky('night',.7,math.radians(80)); sun((35,0,150),'#9ab4ff',1.2)
    else: world_sky('dawn',1.0,math.radians(95)); sun((8,0,180),'#ffb880',3.8)
    sea_plane('#040c1e','#0e2a4a') if kind=='night' else sea_plane('#1a1838','#5a4a7a')
    cliffm=M_stone('#4a4036','#7a6a56',1,False); rock((0,0,-4),18,cliffm,seed=3,scale=(1.4,1.2,1)); rock((-14,10,-6),12,cliffm,seed=4,scale=(1.2,1,1))
    tw=M_stone('#6a5a48','#b09a78',1.6); cyl((0,0,14),3.0,18,tw,v=24); cyl((0,0,23.2),3.5,.6,tw,v=24)
    for i in range(12):
        a=i/12*6.283; box((math.cos(a)*3.2,math.sin(a)*3.2,24.0),(1.0,.7,1.0),tw,rot=(0,0,a))
    plane((0,0,23.55),6.6,6.6,M_stone('#6a5a48','#9a8466',2.5,True),rot=(0,0,0))
    win=M_emit('#ffb040',6 if kind=='night' else .4); box((0,-3.0,17),(1.0,.3,1.6),win)
    if kind=='night': point((0,-4,17),'#ffa040',400,.3); sphere((-40,140,70),3,M_emit('#eef3ff',8))
    olive(-8,-6,1.2,seed=2); cypress(7,-5,1.3)
    islands(seed=5,n=4,dist=(150,400))
    return {'top':(0,0,23.85)}

# L11 : sea surface at sunset, Icaria island far away
def L_seasunset():
    world_sky('sunset',1.0,math.radians(90)); sun((6,0,180),'#ff9a60',3.5)
    sea_plane('#120a26','#6a3a5a')
    rock((-30,260,-8),40,M_stone('#1a1424','#3a2a40',1,False),seed=6,scale=(2.4,1,.7))   # Icaria silhouette
    rock((70,320,-6),20,M_stone('#1a1424','#3a2a40',1,False),seed=7,scale=(2,1,.6))
    fm=M_flat('#efe4cc',.7); r=random.Random(9)
    for i in range(16): f=sphere((r.uniform(-5,5),r.uniform(6,22),.06),1,fm,sub=1,scale=(.06,.28,.02)); f.rotation_euler.z=r.uniform(0,6.28); fc=f.driver_add('location',2); fc.driver.expression=f'.06+.05*sin(frame*.08+{i})'
    return {}

BUILD={'L1':lambda:L_sky('day'),'L2':L_workshop,'L3':L_port,'L4':lambda:L_knossos('day'),'L4s':lambda:L_knossos('sunset'),'L5':L_throne,'L6':L_labyrinth,
       'L7':lambda:L_tower('night'),'L8':lambda:L_tower('dawn'),'L9':lambda:L_sky('aegean'),'L10':lambda:L_sky('gold'),'L11':L_seasunset}
