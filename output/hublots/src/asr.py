import sys, sherpa_onnx, soundfile as sf, numpy as np, json
d="/tmp/claude-0/hub/models/sherpa-onnx-whisper-small"
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{d}/small-encoder.int8.onnx",decoder=f"{d}/small-decoder.int8.onnx",tokens=f"{d}/small-tokens.txt",language="fr",task="transcribe",num_threads=4)
a,sr=sf.read(sys.argv[1],dtype='float32')
J=json.load(open(sys.argv[1].replace('.wav','.json')))
for sg in J['segs']:
    s=r.create_stream(); s.accept_waveform(sr,a[int(sg['s']*sr):int(sg['e']*sr)]); r.decode_stream(s); print(sg['id'],'|',s.result.text.strip())
