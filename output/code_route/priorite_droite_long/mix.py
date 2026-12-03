import json,subprocess
OFF={"hook":.3,"question":5.3,"answer":14.6,"piege1":25.8,"piege2":35.6,"panneau":48.9,"recap":56.6}
DUR=68.0
# effets : (fichier, temps, volume)
FX=[("pop",.3,.6),("alert",.5,.45),("pop",6.7,.5),("tick",11.3,.9),("tick",12.3,.9),("tick",13.3,.9),("ding",14.55,.8),("brake",15.1,.5),("pop",14.75,.4),("carpass",16.6,.55),("engine",21.0,.5),("pop",21.0,.4),
 ("whoosh",24.85,.7),("alert",25.85,.45),("brake",27.6,.45),("pop",28.45,.4),("pop",29.65,.45),("carpass",30.3,.5),("engine",33.2,.45),
 ("whoosh",34.85,.7),("alert",35.65,.45),("ding",38.5,.75),("pop",38.65,.4),("carpass",39.6,.5),("pop",42.25,.45),("pop",43.2,.45),
 ("whoosh",48.15,.7),("ding",51.3,.75),("whoosh",55.85,.7),("pop",56.65,.45),("ding",58.8,.6),("pop",60.95,.45),("pop",63.4,.5),("ding",65.6,.6)]
inp=[];flt=[];k=0
def addin(f):
  global k;inp.extend(["-i",f]);k+=1;return k-1
vl=[]
for sid,o in OFF.items():
  i=addin(f"audio/{sid}.mp3");flt.append(f"[{i}:a]adelay={int(o*1000)}:all=1,volume=1.0[v{i}]");vl.append(f"[v{i}]")
flt.append(f"{''.join(vl)}amix=inputs={len(vl)}:normalize=0,apad=whole_dur={DUR}[voice]")
fl=[]
for n,(f,t,v) in enumerate(FX):
  i=addin(f"audio/sfx_{f}.mp3");flt.append(f"[{i}:a]adelay={int(t*1000)}:all=1,volume={v}[f{n}]");fl.append(f"[f{n}]")
flt.append(f"{''.join(fl)}amix=inputs={len(fl)}:normalize=0,apad=whole_dur={DUR}[fx]")
m=addin("audio/music.mp3")
flt.append(f"[{m}:a]atrim=0:{DUR},volume=0.22,afade=t=in:d=1.5,afade=t=out:st={DUR-3}:d=3[mus]")
flt.append("[voice]asplit=2[voice1][vkey]")
flt.append("[mus][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[musd]")
flt.append(f"[voice1][fx][musd]amix=inputs=3:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=9[out]")
cmd=["ffmpeg","-y","-v","error",*inp,"-filter_complex",";".join(flt),"-map","[out]","-ar","48000","-c:a","aac","-b:a","192k","audio/mix.m4a"]
subprocess.run(cmd,check=True);print("mix ok")
