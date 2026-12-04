import json,urllib.request,base64
S=json.load(open('script.json'));VID="IHngRooVccHyPqB4uQkG"
for i,s in enumerate(S):
  body={"text":s["text"],"model_id":"eleven_multilingual_v2","voice_settings":{"stability":.45,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}
  if i>0: body["previous_text"]=S[i-1]["text"]
  if i<len(S)-1: body["next_text"]=S[i+1]["text"]
  rq=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VID}/with-timestamps?output_format=mp3_44100_192",data=json.dumps(body).encode(),headers={"xi-api-key":"proxy-injected","Content-Type":"application/json"})
  d=json.load(urllib.request.urlopen(rq))
  open(f"audio/{s['id']}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
  json.dump(d["alignment"],open(f"audio/{s['id']}.json","w"),ensure_ascii=False)
  print(s["id"],round(d["alignment"]["character_end_times_seconds"][-1],2))
