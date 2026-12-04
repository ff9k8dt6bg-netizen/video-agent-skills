import json,re
S=json.load(open('script.json'))
OFF={"hook":.3,"question":5.3,"answer":14.6,"piege1":25.8,"piege2":35.6,"panneau":48.9,"recap":56.6}
DUR=68.0
words=[];segs=[]
for s in S:
  a=json.load(open(f"audio/{s['id']}.json"));ch=a["characters"];st=a["character_start_times_seconds"];en=a["character_end_times_seconds"];o=OFF[s['id']]
  cur=None
  for c,t0,t1 in zip(ch,st,en):
    if c.isspace():
      if cur: words.append(cur);cur=None
      continue
    if cur is None: cur={"w":c,"t0":round(t0+o,3),"t1":round(t1+o,3),"seg":s['id']}
    else: cur["w"]+=c;cur["t1"]=round(t1+o,3)
  if cur: words.append(cur)
  segs.append({"id":s['id'],"t0":o,"t1":round(o+en[-1],3)})
# ponctuation isolée (« ? », « : », « ! ») collée au mot précédent avec une espace insécable
mw=[]
for w in words:
  if mw and re.fullmatch(r"[?!:;…»]+",w["w"]) and mw[-1]["seg"]==w["seg"]: mw[-1]["w"]+="\u00a0"+w["w"];mw[-1]["t1"]=w["t1"]
  else: mw.append(w)
words=mw
# cartes de sous-titres : une phrase par carte, coupée en deux parts équilibrées si > 40 caractères
L=lambda ws:sum(len(x["w"])+1 for x in ws)
sents=[];cur=[]
for w in words:
  if cur and w["seg"]!=cur[-1]["seg"]: sents.append(cur);cur=[]
  cur.append(w)
  if re.search(r"[.?!…]$",w["w"]): sents.append(cur);cur=[]
if cur: sents.append(cur)
cards=[]
def card(ws): cards.append({"w":[words.index(x) for x in ws],"t0":ws[0]["t0"],"t1":ws[-1]["t1"]})
for ws in sents:
  if L(ws)<=40: card(ws);continue
  n=len(ws);best=min(range(1,n),key=lambda k:abs(L(ws[:k])-L(ws[k:]))+(0 if re.search(r"[,:]$",ws[k-1]["w"]) else 6))
  for part in (ws[:best],ws[best:]):
    if L(part)<=40: card(part)
    else:
      m=len(part);bb=min(range(1,m),key=lambda k:abs(L(part[:k])-L(part[k:])));card(part[:bb]);card(part[bb:])
json.dump({"dur":DUR,"words":words,"segs":segs,"cards":cards},open("timeline.json","w"),ensure_ascii=False)
open("timeline.js","w").write("window.TL="+json.dumps({"dur":DUR,"words":words,"segs":segs,"cards":cards},ensure_ascii=False)+";")
print(len(words),"mots",len(cards),"cartes")
for c in cards[:40]: print(round(c["t0"],2),round(c["t1"],2)," ".join(words[i]["w"] for i in c["w"]))
