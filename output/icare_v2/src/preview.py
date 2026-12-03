import sys; sys.path.insert(0,'/tmp/claude-0/hub/v2')
from locs import *
loc=sys.argv[1]
V={'L1':((0,-10,32),(0,40,26),None),'L2':((3.2,-4.5,2.0),(-.3,2,1.3),(-1.2,1.3,0)),'L3':((-1.5,9,1.8),(-4,0,2.0),(-4,1.5,.5)),
 'L4':((3,-2,1.5),(1,6,1.8),(1.2,4.5,0)),'L4s':((3,-2,1.5),(1,6,1.8),(1.2,4.5,0)),'L5':((.8,1.4,.9),(0,6.6,1.6),(0,6.6,0)),'L6':((0,-.5,42),(0,0,0),None),
 'L7':((-30,-40,14),(0,0,16),None),'L8':((2.5,-5.5,25.4),(0,0,24.8),(-.4,-.6,23.85)),'L9':((0,-10,30),(0,60,18),None),'L10':((0,-10,26),(0,50,34),None),'L11':((0,-4,1.2),(0,40,3),None)}
sc=reset((405,720),4); BUILD[loc]()
p,t,c=V[loc]; cam=camera(30 if loc!='L6' else 24, 2.8 if c else None, 5); cam_keys(cam,[(1,p,t)])
if c: char_plane('D','/tmp/claude-0/hub/v2/spr_test',1,c,cam=cam)
compositor()
sc.frame_set(1); sc.render.filepath=f'/tmp/claude-0/hub/v2/prev/{loc}.jpg'; bpy.ops.render.render(write_still=True)
