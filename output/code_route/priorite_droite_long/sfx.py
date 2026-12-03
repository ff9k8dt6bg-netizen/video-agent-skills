import json,urllib.request
FX={"whoosh":("quick airy whoosh transition, clean, short",0.8),
"tick":("single soft clock tick, clean, dry",0.5),
"ding":("bright cheerful correct answer chime, game show success, clean",1.2),
"alert":("short playful cartoon warning alert, two-tone boing, not scary",1.0),
"pop":("soft bubbly UI pop, short, clean",0.5),
"carpass":("small city car passing by at moderate speed, left to right, clean, no music",2.5),
"brake":("car gently braking to a stop on asphalt, soft tire noise, short",1.5),
"engine":("small car accelerating gently from a stop, city street, short",2.0)}
for k,(p,d) in FX.items():
  rq=urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation",data=json.dumps({"text":p,"duration_seconds":d,"prompt_influence":0.5}).encode(),headers={"xi-api-key":"proxy-injected","Content-Type":"application/json"})
  try: open(f"audio/sfx_{k}.mp3","wb").write(urllib.request.urlopen(rq).read());print("ok",k)
  except urllib.error.HTTPError as e: print("ERR",k,e.code,e.read()[:200])
# musique de fond
body={"prompt":"light upbeat minimal instrumental background for an educational short video, soft plucks, marimba and light percussion, positive and focused, no vocals, steady tempo 100 bpm, unobtrusive","music_length_ms":70000}
rq=urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128",data=json.dumps(body).encode(),headers={"xi-api-key":"proxy-injected","Content-Type":"application/json"})
try: open("audio/music.mp3","wb").write(urllib.request.urlopen(rq,timeout=280).read());print("ok music")
except urllib.error.HTTPError as e: print("ERR music",e.code,e.read()[:300])
