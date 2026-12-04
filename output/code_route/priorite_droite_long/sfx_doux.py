# sons d'interface doux, synthétisés localement (aucune attaque sèche) : souffle de transition et carillon
import subprocess
def peak(f):
    o=subprocess.run(["ffmpeg","-i",f,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    return float([l for l in o.splitlines() if "max_volume" in l][0].split(":")[1].split()[0])
def norm(src,dst,target):
    subprocess.run(["ffmpeg","-y","-v","error","-i",src,"-af",f"volume={target-peak(src)}dB","-ar","48000",dst],check=True)
# souffle : bruit rose filtré, montée 0,4 s (courbe douce), extinction 0,7 s
subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i","anoisesrc=color=pink:duration=1.15:seed=7:amplitude=0.6",
 "-af","highpass=f=300,lowpass=f=2000,afade=t=in:st=0:d=0.42:curve=qsin,afade=t=out:st=0.45:d=0.7:curve=qsin","/tmp/_sw.wav"],check=True)
norm("/tmp/_sw.wav","audio/sfx_swoosh_doux.wav",-17)
# carillon : sol5 puis do6, attaque 20 ms, décroissance exponentielle
import numpy as np,wave
sr=48000;t=np.arange(int(1.3*sr))/sr
def note(f,t0):
    u=np.clip(t-t0,0,None);return np.sin(2*np.pi*f*u)*np.exp(-3.5*u)*np.clip(u/0.02,0,1)*(t>=t0)
y=0.3*(note(784,0)+note(1046.5,0.13));y*=np.clip((1.3-t)/0.4,0,1)
w=wave.open("/tmp/_ch.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
norm("/tmp/_ch.wav","audio/sfx_chime_doux.wav",-16)
# pop adouci : même son, attaque arrondie et sans aigus
subprocess.run(["ffmpeg","-y","-v","error","-i","audio/sfx_pop.mp3","-af","afade=t=in:d=0.012,lowpass=f=2500","/tmp/_pop.wav"],check=True)
norm("/tmp/_pop.wav","audio/sfx_pop_doux.wav",-12)
print("ok")
