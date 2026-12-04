import json,urllib.request,base64,sys
TXT="Carrefour sans panneau, sans feu. Toi, tu passes… ou tu t'arrêtes ? Réponse : tu t'arrêtes ! La voiture rouge arrive par ta droite : elle est prioritaire. C'est la priorité à droite."
V=[("1_Adina","FvmvwvObRqIHojkEGh5N"),("2_Victoria","O31r762Gb3WFygrEOGh0"),("3_Audrey","McVZB9hVxVSk3Equu8EH"),("4_Maxime","5Qfm4RqcAer0xoyWtoHC"),("5_Leo","AfbuxQ9DVtS4azaxN1W7"),("6_Corentin","IHngRooVccHyPqB4uQkG")]
for name,vid in V:
  body=json.dumps({"text":TXT,"model_id":"eleven_multilingual_v2","voice_settings":{"stability":.45,"similarity_boost":.8,"style":.35,"use_speaker_boost":True}}).encode()
  rq=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",data=body,headers={"xi-api-key":"proxy-injected","Content-Type":"application/json"})
  try:
    open(name+".mp3","wb").write(urllib.request.urlopen(rq).read());print("ok",name)
  except urllib.error.HTTPError as e:print("ERR",name,e.code,e.read()[:300])
