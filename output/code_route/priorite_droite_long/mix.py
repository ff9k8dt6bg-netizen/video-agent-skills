import json,subprocess
subprocess.run(["python3","sfx_doux.py"],check=True)
# sons de voiture doux : tirés du passage feutré (montée = démarrage, descente = arrêt), sans aigus, fondus longs, crête à -14 dBFS
SRC="audio/sfx_carpass.mp3"
DOUX={"carpass":"atrim=0:2.5,afade=t=in:d=0.5,afade=t=out:st=1.7:d=0.8",
 "engine":"atrim=0.2:1.6,asetpts=PTS-STARTPTS,afade=t=in:d=0.45,afade=t=out:st=0.9:d=0.5",
 "brake":"atrim=1.0:2.4,asetpts=PTS-STARTPTS,afade=t=in:d=0.2,afade=t=out:st=0.5:d=0.9"}
for k,f in DOUX.items():
  out=f"audio/sfx_{k}_doux.wav"
  subprocess.run(["ffmpeg","-y","-v","error","-i",SRC,"-af",f"highpass=f=70,lowpass=f=3200,{f}","-ar","48000",out],check=True)
  mx=float([l for l in subprocess.run(["ffmpeg","-i",out,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr.splitlines() if "max_volume" in l][0].split(":")[1].split()[0])
  subprocess.run(["ffmpeg","-y","-v","error","-i",out,"-af",f"volume={-14-mx}dB",out+".tmp.wav"],check=True);subprocess.run(["mv",out+".tmp.wav",out])
OFF={"hook":.3,"question":5.3,"answer":14.6,"piege1":25.8,"piege2":35.6,"panneau":48.9,"recap":56.6}
DUR=68.0
# effets : (fichier, temps, volume)
FX=[("popd",.3,.6),("chime",.5,.45),("popd",6.7,.5),("tick",11.3,.9),("tick",12.3,.9),("tick",13.3,.9),("ding",14.55,.8),("brake",15.1,.8),("popd",14.75,.4),("carpass",16.6,.8),("engine",21.0,.8),("popd",21.0,.4),
 ("swoosh",24.55,.7),("chime",25.85,.45),("brake",27.6,.8),("popd",28.45,.4),("popd",29.65,.45),("carpass",30.3,.8),("engine",33.2,.8),
 ("swoosh",34.55,.7),("chime",35.65,.45),("ding",38.5,.75),("popd",38.65,.4),("carpass",39.6,.8),("popd",42.25,.45),("popd",43.2,.45),
 ("swoosh",47.85,.7),("ding",51.3,.75),("swoosh",55.55,.7),("popd",56.65,.45),("ding",58.8,.6),("popd",60.95,.45),("popd",63.4,.5),("ding",65.6,.6)]
inp=[];flt=[];k=0
def addin(f):
  global k;inp.extend(["-i",f]);k+=1;return k-1
vl=[]
for sid,o in OFF.items():
  i=addin(f"audio/{sid}.mp3");flt.append(f"[{i}:a]adelay={int(o*1000)}:all=1,volume=1.0[v{i}]");vl.append(f"[v{i}]")
flt.append(f"{''.join(vl)}amix=inputs={len(vl)}:normalize=0,apad=whole_dur={DUR}[voice]")
fl=[]
for n,(f,t,v) in enumerate(FX):
  LOC={"swoosh":"audio/sfx_swoosh_doux.wav","chime":"audio/sfx_chime_doux.wav","popd":"audio/sfx_pop_doux.wav"}
  i=addin(LOC.get(f) or (f"audio/sfx_{f}_doux.wav" if f in DOUX else f"audio/sfx_{f}.mp3"));flt.append(f"[{i}:a]adelay={int(t*1000)}:all=1,volume={v}[f{n}]");fl.append(f"[f{n}]")
flt.append(f"{''.join(fl)}amix=inputs={len(fl)}:normalize=0,apad=whole_dur={DUR}[fx]")
m=addin("audio/music.mp3")
flt.append(f"[{m}:a]atrim=0:{DUR},volume=0.22,afade=t=in:d=1.5,afade=t=out:st={DUR-3}:d=3[mus]")
flt.append("[voice]asplit=2[voice1][vkey]")
flt.append("[mus][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[musd]")
flt.append(f"[voice1][fx][musd]amix=inputs=3:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=9[out]")
cmd=["ffmpeg","-y","-v","error",*inp,"-filter_complex",";".join(flt),"-map","[out]","-ar","48000","-c:a","aac","-b:a","192k","audio/mix.m4a"]
subprocess.run(cmd,check=True);print("mix ok")
