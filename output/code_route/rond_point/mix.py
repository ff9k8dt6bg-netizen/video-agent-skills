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
OFF={"hook":.3,"question":5.4,"answer":16.0,"piege1":26.4,"piege2":36.0,"panneau":46.6,"recap":54.6}
DUR=68.0
# effets : (fichier, temps, volume)
FX=[("popd",.3,.6),("chime",.5,.45),("popd",6.6,.5),("brake",8.3,.8),("tick",12.9,.9),("tick",13.9,.9),("tick",14.9,.9),("ding",15.95,.8),
 ("popd",16.05,.4),("popd",16.8,.4),("carpass",17.2,.8),("engine",21.6,.8),("popd",21.6,.4),
 ("swoosh",25.55,.7),("chime",26.45,.45),("popd",28.3,.45),("popd",31.4,.4),("carpass",31.9,.7),
 ("swoosh",35.35,.7),("chime",36.05,.45),("popd",36.1,.4),("popd",38.65,.4),("brake",39.8,.8),("popd",40.6,.45),("carpass",42.2,.8),("engine",44.3,.7),
 ("swoosh",45.85,.7),("popd",48.6,.45),("popd",51.5,.45),("carpass",51.6,.6),
 ("swoosh",53.85,.7),("popd",54.65,.45),("ding",54.7,.6),("popd",58.35,.45),("popd",60.0,.45),("popd",62.1,.5),("ding",64.4,.6)]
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
