# python3 render_shot.py N [preview]   -> renders shot N frames to frames/sNN/####.jpg (or 3 preview stills)
import sys, os, random, math
sys.path.insert(0,'/tmp/claude-0/hub/v2')
from locs import *
from shots import *
N=int(sys.argv[1]); PREV=len(sys.argv)>2
s=[x for x in S if x['n']==N][0]; nf=round((s['e']-s['s'])*30)
sc=reset((405,720) if PREV else (810,1440),4 if PREV else 5)
sc.frame_start=1; sc.frame_end=nf
BUILD[s['loc']]()
F=lambda u:1+u*(nf-1)

# ---- characters
planes={}
cam=camera(s.get('lens',32))
for c in s.get('chars',[]):
    d=f'/tmp/claude-0/hub/v2/spr/s{N:02d}_{c["id"]}'
    o=char_plane(c['id'],d,nf,c['path'][0][1],height=c.get('h',1.7),tint=TINT.get(s['loc'],'#ffffff'),cam=cam,shadow=c.get('shadow',True),box=c.get('box',False))
    if len(c['path'])>1:
        for u,p in c['path']:
            o.location=p; o.keyframe_insert('location',frame=F(u))
        for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action,'fcurves') else []:
            for k in fc.keyframe_points: k.interpolation='LINEAR'
    planes[c['id']]=c

# ---- camera
if 'topdown' in s:
    for u,p,rz in s['topdown']:
        cam.location=p; cam.rotation_euler=(0,0,math.radians(rz)); cam.keyframe_insert('location',frame=F(u)); cam.keyframe_insert('rotation_euler',frame=F(u))
else:
    keys=[]
    if s.get('follow'):
        c=s['chars'][0]
        for u in (0,.25,.5,.75,1):
            off_p=lerp3(s['cam'][0][1],s['cam'][1][1],u); off_t=lerp3(s['cam'][0][2],s['cam'][1][2],u); base=path_at(c['path'],u)
            keys.append((F(u),add(base,off_p),add(base,off_t)))
    else:
        for u,p,t in s['cam']: keys.append((F(u),p,t))
    tgt=cam_keys(cam,keys)
    if s.get('dof'):
        cam.data.dof.use_dof=True; cam.data.dof.aperture_fstop=s['dof'][0]; cam.data.dof.focus_object=tgt
    if s.get('shake'):
        act=cam.animation_data.action
        fcs=[]
        try: fcs=list(act.fcurves)
        except Exception:
            try: fcs=[fc for l in act.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
            except Exception: fcs=[]
        for fc in fcs:
            if fc.data_path=='location':
                m=fc.modifiers.new('NOISE'); m.scale=3; m.strength=s['shake']*4; m.phase=fc.array_index*7

# ---- extras
r=random.Random(N)
for kind,a in s.get('extras',[]):
    if kind in ('feathers','feathers_float'):
        fm=M_flat('#f4ead6',.7,emis='#f4ead6',es=.25); n=a.get('n',10)
        for i in range(n):
            st=add(a['c'],(r.uniform(-1,1)*a.get('spread',1),r.uniform(-1,1)*a.get('spread',1)*.5,r.uniform(-1,1)*a.get('spread',1)))
            f=sphere(st,1,fm,sub=1,scale=(.05,.22,.015)); f.rotation_euler=(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))
            if kind=='feathers':
                dr=(r.uniform(-1,1),r.uniform(-.6,.6),r.uniform(-.3,1)); b=a.get('burst',1.2)
                en=add(st,(dr[0]*b,dr[1]*b,dr[2]*b+a.get('rise',0)*r.uniform(.6,1.2)))
            else: en=add(st,(r.uniform(-.6,.6),r.uniform(-.3,.3),r.uniform(-.2,.5)))
            f.keyframe_insert('location',frame=1); f.keyframe_insert('rotation_euler',frame=1)
            f.location=en; f.rotation_euler=(f.rotation_euler[0]+r.uniform(2,6),f.rotation_euler[1]+r.uniform(-3,3),f.rotation_euler[2]+r.uniform(2,6))
            f.keyframe_insert('location',frame=nf); f.keyframe_insert('rotation_euler',frame=nf)
    if kind=='waxpot':
        x,y,z=a['c']; cyl((x,y,z+.12),.2,.24,M_stone('#8a4a22','#c87a42',6,False),v=16); cyl((x,y,z+.25),.18,.03,M_flat('#f0c060',.3,emis='#f0a030',es=.6),v=16); flame((x+.3,y-.1,z),.2,'#ffa040',120)
    if kind=='motes_small': motes(a['c'],(1.0,.8,.8),40,'#ffe0b0',.008,8,seed=N)
    if kind=='near_clouds':
        m=M_flat('#fff2e6',.9,emis='#fff2e6',es=.35)
        for i in range(7):
            y=a['y0']+i*(a['y1']-a['y0'])/6; sd=-1 if i%2 else 1
            for k in range(4): sphere((sd*r.uniform(3,5)+r.uniform(-.8,.8),y+r.uniform(-.6,.6),a['z']+r.uniform(-1.5,1.0)),r.uniform(.8,1.4),m,sub=2,scale=(1.2,1,.8))
    if kind=='splash':
        x,y,z=a['c']; f0=F(a['at']); wm=M_flat('#eaf6ff',.4,emis='#bfe0ff',es=.4)
        bpy.ops.mesh.primitive_torus_add(location=(x,y,z+.05),major_radius=.5,minor_radius=.08); ring=bpy.context.object; ring.data.materials.append(wm)
        ring.scale=(0.01,0.01,0.01); ring.keyframe_insert('scale',frame=f0-1); ring.scale=(1,1,1); ring.keyframe_insert('scale',frame=f0+3); ring.scale=(4,4,1); ring.keyframe_insert('scale',frame=nf)
        col=cyl((x,y,z),.5,1,wm,v=16,r2=.05); col.scale=(1,1,.01); col.keyframe_insert('scale',frame=f0-1); col.scale=(1.2,1.2,3.2); col.keyframe_insert('scale',frame=f0+6); col.scale=(1.6,1.6,.01); col.keyframe_insert('scale',frame=f0+22)
        for i in range(24):
            ang=r.uniform(0,6.28); sp=r.uniform(1.5,3.5); dz=r.uniform(2,4.5)
            d=sphere((x,y,z-.5),r.uniform(.06,.14),wm,sub=1); d.keyframe_insert('location',frame=f0-1); d.location=(x,y,z); d.keyframe_insert('location',frame=f0)
            for k in range(1,6):
                tt=k*.12; d.location=(x+math.cos(ang)*sp*tt,y+math.sin(ang)*sp*tt,z+dz*tt-4.9*tt*tt*1.6); d.keyframe_insert('location',frame=f0+k*3.6)
compositor()
out=f'/tmp/claude-0/hub/v2/{"prevs" if PREV else "frames"}/s{N:02d}/'; os.makedirs(out,exist_ok=True)
if PREV:
    for f in (1,(nf+1)//2,nf):
        sc.frame_set(f); sc.render.filepath=out+f'{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath=out+'####'; bpy.ops.render.render(animation=True)
print('DONE shot',N,nf)
