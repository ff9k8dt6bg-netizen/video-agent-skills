# Blender (bpy) scene library for "Icare v2": materials, Minoan props, 11 locations, character planes
import bpy, math, random, os
from mathutils import Vector, Euler
TEX='/tmp/claude-0/hub/v2/tex/'
D=bpy.data

def reset(res=(810,1440),samples=6):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.render.engine='BLENDER_EEVEE'
    sc.render.resolution_x,sc.render.resolution_y=res; sc.render.fps=30
    sc.eevee.taa_render_samples=samples
    try: sc.eevee.use_shadows=True
    except: pass
    sc.view_settings.view_transform='AgX'
    try: sc.view_settings.look='AgX - Punchy'
    except: pass
    sc.render.film_transparent=False
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92
    return sc

def hexrgb(h,a=1.0):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return (*c,a)

# ---------------- materials ----------------
def _m(name):
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; return m,nt,nt.nodes['Principled BSDF']
def ramp(nt,c1,c2,fac_out):
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=hexrgb(c1); r.color_ramp.elements[1].color=hexrgb(c2)
    nt.links.new(fac_out,r.inputs['Fac']); return r
def M_flat(col,rough=.8,metal=0,emis=None,es=1.0):
    m,nt,b=_m('flat'); b.inputs['Base Color'].default_value=hexrgb(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emis: b.inputs['Emission Color'].default_value=hexrgb(emis); b.inputs['Emission Strength'].default_value=es
    return m
def M_stone(c1='#8a7a64',c2='#c9b796',scale=3.0,brick=True,mortar='#4a3e30'):
    m,nt,b=_m('stone'); tc=nt.nodes.new('ShaderNodeTexCoord')
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale*6; n.inputs['Detail'].default_value=6
    nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    r=ramp(nt,c1,c2,n.outputs['Fac'])
    bump=nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=.35
    if brick:
        br=nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=scale; br.inputs['Mortar Size'].default_value=.025
        nt.links.new(tc.outputs['Object'],br.inputs['Vector']); nt.links.new(r.outputs['Color'],br.inputs['Color1'])
        mix=nt.nodes.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.inputs[0].default_value=.25
        nt.links.new(r.outputs['Color'],mix.inputs[6]); nt.links.new(n.outputs['Color'],mix.inputs[7])
        nt.links.new(mix.outputs[2],br.inputs['Color2']); br.inputs['Mortar'].default_value=hexrgb(mortar)
        nt.links.new(br.outputs['Color'],b.inputs['Base Color']); nt.links.new(br.outputs['Fac'],bump.inputs['Height'])
    else:
        nt.links.new(r.outputs['Color'],b.inputs['Base Color']); nt.links.new(n.outputs['Fac'],bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'],b.inputs['Normal']); b.inputs['Roughness'].default_value=.9; return m
def M_wood(c1='#4a2c16',c2='#8a5a32',scale=2.0):
    m,nt,b=_m('wood'); tc=nt.nodes.new('ShaderNodeTexCoord'); w=nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=scale; w.inputs['Distortion'].default_value=6; w.inputs['Detail'].default_value=4
    nt.links.new(tc.outputs['Object'],w.inputs['Vector']); r=ramp(nt,c1,c2,w.outputs['Fac']); nt.links.new(r.outputs['Color'],b.inputs['Base Color'])
    bump=nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=.2; nt.links.new(w.outputs['Fac'],bump.inputs['Height']); nt.links.new(bump.outputs['Normal'],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.6; return m
def M_planks(c1='#4a2c16',c2='#7a4e2a'):
    m,nt,b=_m('planks'); tc=nt.nodes.new('ShaderNodeTexCoord'); br=nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1.2; br.offset=.5
    br.inputs['Brick Width'].default_value=2.4; br.inputs['Row Height'].default_value=.35; br.inputs['Mortar Size'].default_value=.008
    w=nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=1.5; w.inputs['Distortion'].default_value=8
    nt.links.new(tc.outputs['Object'],w.inputs['Vector']); nt.links.new(tc.outputs['Object'],br.inputs['Vector'])
    r=ramp(nt,c1,c2,w.outputs['Fac']); nt.links.new(r.outputs['Color'],br.inputs['Color1']); nt.links.new(r.outputs['Color'],br.inputs['Color2']); br.inputs['Mortar'].default_value=hexrgb('#1e1008')
    nt.links.new(br.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; return m
def M_plaster(col='#d9c49a',dirt='#a88a5e',scale=2):
    m,nt,b=_m('plaster'); tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=8
    nt.links.new(tc.outputs['Object'],n.inputs['Vector']); r=ramp(nt,dirt,col,n.outputs['Fac']); r.color_ramp.elements[0].position=.35
    nt.links.new(r.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; return m
def M_water(deep='#0a2a4a',shallow='#1e6a8a',speed=40):
    m,nt,b=_m('water'); tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=4
    nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
    fc=n.inputs['W'].driver_add('default_value'); fc.driver.expression=f'frame/{speed}'
    bump=nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=.45; nt.links.new(n.outputs['Fac'],bump.inputs['Height']); nt.links.new(bump.outputs['Normal'],b.inputs['Normal'])
    r=ramp(nt,deep,shallow,n.outputs['Fac']); nt.links.new(r.outputs['Color'],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.3; b.inputs['Specular IOR Level'].default_value=.2; return m
def M_emit(col,s=5.0):
    m=D.materials.new('emit'); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=hexrgb(col); e.inputs[1].default_value=s; nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0]); return m
def M_glowfade(col,s=3,alpha=.25):
    m=D.materials.new('beam'); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=hexrgb(col); e.inputs[1].default_value=s
    tr=nt.nodes.new('ShaderNodeBsdfTransparent'); add=nt.nodes.new('ShaderNodeAddShader'); mixs=nt.nodes.new('ShaderNodeMixShader'); mixs.inputs[0].default_value=alpha
    nt.links.new(tr.outputs[0],mixs.inputs[1]); nt.links.new(e.outputs[0],mixs.inputs[2]); nt.links.new(mixs.outputs[0],nt.nodes['Material Output'].inputs[0])
    try: m.surface_render_method='BLENDED'
    except: m.blend_method='BLEND'
    return m
def M_image(path,rough=.9,emis=0):
    m,nt,b=_m('img'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(path); nt.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if emis: nt.links.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emis
    return m

# ---------------- primitives ----------------
def obj_add(o,mat=None,shadow=True):
    if mat: o.data.materials.append(mat)
    return o
def box(loc,size,mat,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.scale=(size[0]/2,size[1]/2,size[2]/2); return obj_add(o,mat)
def cyl(loc,r,h,mat,v=16,r2=None,rot=(0,0,0)):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,vertices=v,rotation=rot)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=loc,vertices=v,rotation=rot)
    return obj_add(bpy.context.object,mat)
def sphere(loc,r,mat,sub=2,scale=(1,1,1),smooth=True):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r,location=loc,subdivisions=sub); o=bpy.context.object; o.scale=scale
    if smooth: bpy.ops.object.shade_smooth()
    return obj_add(o,mat)
def plane(loc,sx,sy,mat,rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(location=loc,rotation=rot); o=bpy.context.object; o.scale=(sx/2,sy/2,1); return obj_add(o,mat)
def rock(loc,r,mat,seed=0,scale=(1,1,1)):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r,location=loc,subdivisions=3); o=bpy.context.object; o.scale=scale
    md=o.modifiers.new('d','DISPLACE'); tx=D.textures.new(f'rk{seed}','CLOUDS'); tx.noise_scale=r*.6; md.texture=tx; md.strength=r*.45
    return obj_add(o,mat)

# ---------------- lights / world ----------------
def world_sky(name,strength=1.0,rotz=0.0):
    rotz=0.0
    w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree
    env=nt.nodes.new('ShaderNodeTexEnvironment'); env.image=D.images.load(TEX+f'sky_{name}.png')
    env.interpolation='Cubic'
    if rotz:
        mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp.vector_type='VECTOR'; mp.inputs['Rotation'].default_value=(0,0,rotz)
        nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],env.inputs['Vector'])
    bg=nt.nodes['Background']; nt.links.new(env.outputs['Color'],bg.inputs['Color']); bg.inputs['Strength'].default_value=strength; return w
def world_color(col,s=1.0):
    w=D.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=hexrgb(col); w.node_tree.nodes['Background'].inputs[1].default_value=s; return w
def sun(rot_deg,col,energy,angle=2.0):
    bpy.ops.object.light_add(type='SUN',rotation=[math.radians(a) for a in rot_deg]); l=bpy.context.object; l.data.color=hexrgb(col)[:3]; l.data.energy=energy; l.data.angle=math.radians(angle)
    try: l.data.specular_factor=.12
    except: pass
    return l
def point(loc,col,energy,radius=.1):
    bpy.ops.object.light_add(type='POINT',location=loc); l=bpy.context.object; l.data.color=hexrgb(col)[:3]; l.data.energy=energy; l.data.shadow_soft_size=radius; return l
def spot(loc,target,col,energy,size=30,blend=.4):
    bpy.ops.object.light_add(type='SPOT',location=loc); l=bpy.context.object; l.data.color=hexrgb(col)[:3]; l.data.energy=energy; l.data.spot_size=math.radians(size); l.data.spot_blend=blend
    look(l,target); return l
def look(o,target):
    d=Vector(target)-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()

# ---------------- flames / particles ----------------
def flame(loc,s=.25,col='#ffa040',energy=60):
    f=sphere(loc,s*.35,M_emit('#ffcf70',18),sub=2,scale=(1,1,2.0)); f.location.z+=s*.4
    g=sphere(loc,s*.6,M_glowfade(col,6,.35),sub=2,scale=(1,1,1.6)); g.location.z+=s*.45
    for o,amp in ((f,.12),(g,.08)):
        fc=o.driver_add('scale',2); fc.driver.expression=f'{o.scale.z}*(1+{amp}*sin(frame*1.7+{loc[0]*7:.2f})+{amp*.6}*sin(frame*2.9))'
    L=point((loc[0],loc[1],loc[2]+s*1.4),col,energy,.05)
    fc=L.data.driver_add('energy'); fc.driver.expression=f'{energy}*(0.85+0.15*sin(frame*1.3+{loc[1]*5:.2f}))'
    return f
def motes(center,spread,n,col,size=.02,es=8,seed=1,drift=(0,0,.004)):
    r=random.Random(seed); mat=M_emit(col,es); out=[]
    for i in range(n):
        p=(center[0]+r.uniform(-1,1)*spread[0],center[1]+r.uniform(-1,1)*spread[1],center[2]+r.uniform(-1,1)*spread[2])
        o=sphere(p,size*r.uniform(.5,1.3),mat,sub=1); ph=r.uniform(0,6.28); sp=r.uniform(.02,.05)
        for ax,(c,amp,dr) in enumerate(zip(p,spread,drift)):
            fc=o.driver_add('location',ax); fc.driver.expression=f'{c:.3f}+{amp*.15:.3f}*sin(frame*{sp:.3f}+{ph+ax:.2f})+{dr}*frame'
        out.append(o)
    return out

# ---------------- camera ----------------
def camera(lens=32,fstop=None,focus=None):
    bpy.ops.object.camera_add(); c=bpy.context.object; bpy.context.scene.camera=c; c.data.lens=lens; c.data.sensor_fit='VERTICAL'; c.data.sensor_height=36*16/9*0.6
    c.data.clip_end=2000
    if fstop: c.data.dof.use_dof=True; c.data.dof.aperture_fstop=fstop; c.data.dof.focus_distance=focus or 5
    return c
def cam_keys(c,keys,focus_obj=None):
    # keys: list of (frame, pos, target) ; ease in-out bezier
    tgt=D.objects.new('camtgt',None); bpy.context.scene.collection.objects.link(tgt)
    for f,p,t in keys:
        c.location=p; c.keyframe_insert('location',frame=f); tgt.location=t; tgt.keyframe_insert('location',frame=f)
    cn=c.constraints.new('TRACK_TO'); cn.target=tgt; cn.track_axis='TRACK_NEGATIVE_Z'; cn.up_axis='UP_Y'
    if c.data.dof.use_dof: c.data.dof.focus_object=focus_obj or tgt
    return tgt

# ---------------- character planes (2D sprite sequences rendered by chars.html) ----------------
def char_plane(name,seqdir,nframes,loc,height=1.7,tint='#ffffff',cam=None,start=1,shadow=True,billboard=True,box=False):
    # sprite viewBox (svg units, 300 = character height): normal x[-260,260] y[-360,20]; box x[-300,300] y[-470,130]; feet at y=0 -> plane origin at feet
    x0,y0,bw,bh=(-300,-470,600,600) if box else (-260,-360,520,380)
    w=bw/300*height; h=bh/300*height
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,0)); o=bpy.context.object; o.name=name
    for v in o.data.vertices: v.co.x*=w; v.co.y=(v.co.y+0.5)*h-(y0+bh)/300*height
    bpy.ops.object.transform_apply(); o.rotation_euler=(math.radians(90),0,0); bpy.ops.object.transform_apply(rotation=True)
    o.location=loc
    m=D.materials.new(name+'_m'); m.use_nodes=True; nt=m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    tx=nt.nodes.new('ShaderNodeTexImage'); files=sorted(os.listdir(seqdir)); img=D.images.load(os.path.join(seqdir,files[0])); img.source='SEQUENCE'; tx.image=img
    tx.image_user.frame_duration=nframes; tx.image_user.frame_start=start; tx.image_user.use_auto_refresh=True; tx.interpolation='Linear'
    mul=nt.nodes.new('ShaderNodeMix'); mul.data_type='RGBA'; mul.blend_type='MULTIPLY'; mul.inputs[0].default_value=1; mul.inputs[7].default_value=hexrgb(tint)
    nt.links.new(tx.outputs['Color'],mul.inputs[6])
    e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(mul.outputs[2],e.inputs[0]); e.inputs[1].default_value=1.0
    tr=nt.nodes.new('ShaderNodeBsdfTransparent'); ms=nt.nodes.new('ShaderNodeMixShader')
    gt=nt.nodes.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.5; nt.links.new(tx.outputs['Alpha'],gt.inputs[0])
    nt.links.new(gt.outputs[0],ms.inputs[0]); nt.links.new(tr.outputs[0],ms.inputs[1]); nt.links.new(e.outputs[0],ms.inputs[2]); nt.links.new(ms.outputs[0],nt.nodes['Material Output'].inputs[0])
    try: m.surface_render_method='DITHERED'
    except: pass
    try: m.use_transparent_shadow=True
    except: pass
    o.data.materials.append(m)
    if not shadow:
        try: o.visible_shadow=False
        except: pass
    if billboard and cam:
        cn=o.constraints.new('LOCKED_TRACK'); cn.target=cam; cn.track_axis='TRACK_NEGATIVE_Y'; cn.lock_axis='LOCK_Z'
    return o

# ---------------- Minoan props ----------------
def minoan_column(x,y,h=4.2,base_z=0,col='#9c1e14',cap='#151010'):
    c=cyl((x,y,base_z+h/2),.26,h,M_flat(col,.55),v=20,r2=.36)          # wider at top (Minoan)
    cyl((x,y,base_z+h+.12),.48,.24,M_flat(cap,.5),v=20)
    bpy.ops.mesh.primitive_torus_add(location=(x,y,base_z+h-.02),major_radius=.38,minor_radius=.12); t=bpy.context.object; t.data.materials.append(M_flat(cap,.5))
    box((x,y,base_z+h+.32),(1.0,1.0,.16),M_flat(cap,.5)); return c
def horns(x,y,z,s=.6,mat=None):
    mat=mat or M_plaster('#efe4cc','#c8b48e')
    box((x,y,z+s*.15),(s*1.6,s*.4,s*.3),mat)
    for sd in (-1,1): cyl((x+sd*s*.55,y,z+s*.65),s*.18,s*.9,mat,v=8,r2=s*.06)
def labrys(x,y,z,s=.5,mat=None):
    mat=mat or M_flat('#d8a440',.3,.8)
    cyl((x,y,z),.03*s*2,s*2.4,mat,v=8)
    for sd in (-1,1): box((x+sd*s*.35,y,z+s*.8),(s*.6,s*.05,s*.7),mat)
def pithos(x,y,s=1.0,col='#a85a32'):
    p=sphere((x,y,s*.6),s*.45,M_stone(col,'#c8804a',4,False),sub=3,scale=(1,1,1.4)); cyl((x,y,s*1.22),s*.22,s*.12,M_flat('#7a3a1e'),v=16); return p
def olive(x,y,s=1.0,seed=0):
    cyl((x,y,s*.8),.12*s,1.6*s,M_wood('#3a2a1a','#6a4a2a',8),v=8)
    for k in range(4):
        r=random.Random(seed*10+k); sphere((x+r.uniform(-.6,.6)*s,y+r.uniform(-.5,.5)*s,s*(1.8+r.uniform(0,.6))),s*r.uniform(.55,.8),M_stone('#4a5a2a','#7a8a48',3,False),sub=2)
def cypress(x,y,s=1.0):
    cyl((x,y,.3*s),.08*s,.6*s,M_flat('#3a2a1a')); sphere((x,y,2.0*s),.5*s,M_stone('#1e3a1e','#3a5a2a',4,False),sub=2,scale=(1,1,3.6))
def fresco_img(kind,path,w=1024,h=512):
    from PIL import Image,ImageDraw
    if os.path.exists(path): return path
    im=Image.new('RGB',(w,h),'#d9c49a' if kind=='dolphins' else '#9a2a1e'); d=ImageDraw.Draw(im)
    if kind=='dolphins':
        d.rectangle([0,0,w,40],fill='#2a4a7a'); d.rectangle([0,h-40,w,h],fill='#2a4a7a')
        r=random.Random(3)
        for i in range(5):
            cx=120+i*190; cy=200+r.randint(-60,60)
            d.ellipse([cx-80,cy-28,cx+80,cy+28],fill='#3a78b8',outline='#1a1a2a',width=5); d.ellipse([cx-78,cy,cx+60,cy+26],fill='#e8d8a0')
            d.polygon([(cx+70,cy),(cx+120,cy-30),(cx+110,cy+30)],fill='#3a78b8',outline='#1a1a2a'); d.polygon([(cx-20,cy-25),(cx+10,cy-60),(cx+20,cy-25)],fill='#3a78b8',outline='#1a1a2a')
            d.ellipse([cx-60,cy-12,cx-48,cy],fill='#111'); d.line([(cx-80,cy+6),(cx-40,cy+10)],fill='#c8501e',width=5)
        for i in range(30): x=r.randint(0,w); y=r.randint(60,h-60); d.ellipse([x-6,y-6,x+6,y+6],outline='#5a8ab8',width=3)
    else:
        d.rectangle([0,h-60,w,h],fill='#6a1a12')
        for x0 in (220,800):
            d.ellipse([x0-130,250,x0+90,370],fill='#e8d8a0',outline='#1a1010',width=6)        # body
            d.ellipse([x0+40,170,x0+120,250],fill='#e8d8a0',outline='#1a1010',width=6)        # head
            d.polygon([(x0+110,200),(x0+160,215),(x0+110,228)],fill='#c8501e')              # beak
            for k in range(5): d.line([(x0+60,180),(x0+20-k*12,110-k*6)],fill='#2bb0b0',width=8) # crest
            for lx in (x0-100,x0-40,x0+40,x0+70): d.line([(lx,360),(lx,h-62)],fill='#e8d8a0',width=14)
            d.ellipse([x0+80,195,x0+92,207],fill='#111')
        for i in range(12): d.line([(i*90,30),(i*90+60,90)],fill='#e8b440',width=6)
        d.rectangle([0,0,w,24],fill='#2bb0b0')
    im.save(path); return path

def compositor(glare=True,threshold=.85,size=8,mix=0.0):
    sc=bpy.context.scene
    try:
        sc.use_nodes=True; nt=sc.node_tree
    except Exception:
        nt=None
    if nt is None:
        try:
            ng=D.node_groups.new('comp','CompositorNodeTree'); sc.compositing_node_group=ng; nt=ng
            gi=nt.nodes.new('NodeGroupInput') if False else None
        except Exception: return
    try:
        rl=nt.nodes.get('Render Layers') or nt.nodes.new('CompositorNodeRLayers')
        comp=nt.nodes.get('Composite')
        if comp is None:
            try: comp=nt.nodes.new('CompositorNodeComposite')
            except Exception:
                comp=nt.nodes.new('NodeGroupOutput'); nt.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
        g=nt.nodes.new('CompositorNodeGlare')
        try: g.glare_type='FOG_GLOW'; g.threshold=threshold; g.size=size; g.mix=mix
        except Exception:
            g.inputs['Type'].default_value='Fog Glow' if 'Type' in g.inputs else None
            for k,v in (('Threshold',threshold),('Strength',.6)):
                if k in g.inputs: g.inputs[k].default_value=v
        nt.links.new(rl.outputs['Image'],g.inputs['Image']); nt.links.new(g.outputs['Image'],comp.inputs[0])
    except Exception as e: print('compositor skipped',e)
