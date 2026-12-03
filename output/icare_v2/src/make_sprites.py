import json, subprocess, sys, os, bisect
sys.path.insert(0,'/tmp/claude-0/hub/v2'); from shots import *
cues=json.load(open('/tmp/claude-0/hub/v2/mouth.json'))['mouthCues']; starts=[c['start'] for c in cues]
def mouth(t):
    i=bisect.bisect_right(starts,t)-1; return cues[i]['value'] if i>=0 and t<cues[i]['end'] else 'X'
only=set(int(x) for x in sys.argv[1:]) if len(sys.argv)>1 else None
for s in S:
    if only and s['n'] not in only: continue
    nf=round((s['e']-s['s'])*30)
    for c in s.get('chars',[]):
        specs=[]
        for f in range(nf):
            t=s['s']+f/30; u=f/max(1,nf-1)
            o=dict(k=c['k'],rim=RIM.get(s['loc'],'#7fb0ff'),light=1,box=c.get('box',False),t=t); o.update(c['spec'])
            if 'fn' in c: o.update(c['fn'](t,u))
            if c.get('lips'): o['mouth']=mouth(t)
            specs.append(o)
        d=f'/tmp/claude-0/hub/v2/spr/s{s["n"]:02d}_{c["id"]}'; os.makedirs(d,exist_ok=True)
        json.dump(specs,open(d+'.json','w'))
        subprocess.run(['node','/tmp/claude-0/hub/v2/sprite.js',d+'.json',d],check=True)
        print('sprites',s['n'],c['id'],nf,flush=True)
