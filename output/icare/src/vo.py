# Synthesize each segment N times with piper, keep the take whisper transcribes best,
# map phoneme alignments to caption tokens, write vo.wav + vo.json (word timings)
import json, sys, re, difflib, unicodedata, numpy as np, wave, sherpa_onnx
from piper import PiperVoice, SynthesisConfig
voice=sys.argv[1]; ls=float(sys.argv[2]); out=sys.argv[3]; TAKES=int(sys.argv[4]) if len(sys.argv)>4 else 5
LEAD=0.12
S=json.load(open('/tmp/claude-0/hub/myth/script.json'))
v=PiperVoice.load(f"/tmp/claude-0/hub/models/vits-piper-{voice}/{voice}.onnx", include_alignments=True)
d="/tmp/claude-0/hub/models/sherpa-onnx-whisper-small"
asr=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{d}/small-encoder.int8.onnx",decoder=f"{d}/small-decoder.int8.onnx",tokens=f"{d}/small-tokens.txt",language="fr",task="transcribe",num_threads=4)
def norm(t):
    t=t.lower().replace('comet','comète').replace('’',"'")
    t=re.sub(r"[^\w' ]+"," ",t); return " ".join(t.split())
PUN=set(' ,.!?:;…^$_')
def synth(text):
    audio=[]; al=[]
    for ch in v.synthesize(text, syn_config=SynthesisConfig(length_scale=ls, noise_scale=0.55, noise_w_scale=0.7), include_alignments=True):
        sr=ch.sample_rate; audio.append(ch.audio_float_array); al+=ch.phoneme_alignments or []
    return np.concatenate(audio).astype(np.float32), al, sr
pieces=[]; t=LEAD; words=[]; segs=[]; report=[]
for seg in S['segments']:
    ref=norm(" ".join(k[0] for k in seg['tokens']))
    best=None
    for k in range(TAKES):
        a,al,sr=synth(seg['say'])
        st=asr.create_stream(); st.accept_waveform(sr,np.concatenate([a,np.zeros(sr//3,np.float32)])); asr.decode_stream(st)
        hyp=norm(st.result.text); sc=difflib.SequenceMatcher(None,ref,hyp).ratio()
        if best is None or sc>best[0]: best=(sc,a,al,hyp)
        if sc>0.97: break
    sc,a,al,hyp=best; report.append((seg['id'],round(sc,3),hyp))
    spans=[]; pos=0; cur=None
    for p in al:
        n=p.num_samples
        if p.phoneme in PUN:
            if cur is not None: spans.append(cur); cur=None
        else:
            cur=[pos,pos+n] if cur is None else [cur[0],pos+n]
        pos+=n
    if cur: spans.append(cur)
    scale=len(a)/max(pos,1)
    W=int(0.01*sr); rms=np.sqrt(np.convolve(a*a,np.ones(W)/W,'same')); thr=rms.max()*0.03
    nz=np.where(rms>thr)[0]; s0=max(0,nz[0]-int(0.04*sr)); s1=min(len(a),nz[-1]+int(0.2*sr))
    a=a[s0:s1].copy(); f=int(0.05*sr); a[-f:]*=np.linspace(1,0,f)
    toks=seg['tokens']
    # group tokens: count-0 tokens share the next span (split by character length)
    groups=[]; g=[]
    for k in toks:
        g.append(k)
        if k[1]>0: groups.append(g); g=[]
    need=sum(sum(x[1] for x in g) for g in groups)
    if len(spans)!=need: print("WARN",seg['id'],len(spans),need,file=sys.stderr)
    i=0
    for g in groups:
        n=sum(x[1] for x in g); sp=spans[i:i+n] if i+n<=len(spans) else spans[-1:]; i+=n
        A=sp[0][0]*scale; B=sp[-1][1]*scale; L=sum(len(x[0]) for x in g); acc=0
        for x in g:
            ws=A+(B-A)*acc/L; acc+=len(x[0]); we=A+(B-A)*acc/L
            words.append({"w":x[0],"k":len(x)>2,"s":round(t+max(0,ws-s0)/sr,3),"e":round(t+(we-s0)/sr,3),"seg":seg['id']})
    segs.append({"id":seg['id'],"s":round(t,3),"e":round(t+len(a)/sr,3)})
    pieces.append(a); t+=len(a)/sr
    pieces.append(np.zeros(int(seg['gap']*sr),np.float32)); t+=seg['gap']
o=np.concatenate([np.zeros(int(LEAD*sr),np.float32)]+pieces)
with wave.open(out,'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())
json.dump({"words":words,"segs":segs,"dur":round(t,3)},open(out.replace('.wav','.json'),'w'),ensure_ascii=False,indent=0)
for r in report: print(*r,sep=" | ")
print("dur",round(t,2))
