"""Compare les vidéos. Ajouter un relevé : python3 bipo/stats.py add youtube ep5 vues likes commentaires  |  Bilan : python3 bipo/stats.py
Nouvelle vidéo : python3 bipo/stats.py pub ep5 2026-12-28T17:00"""
import json,sys,os
from datetime import datetime as D
from zoneinfo import ZoneInfo
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"stats.json"); S=json.load(open(F)); a=sys.argv[1:]
if a and a[0]=="add": S["releves"].append(dict(releve=D.now(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%dT%H:%M"),plateforme=a[1],video=a[2],vues=int(a[3]),likes=int(a[4]),commentaires=int(a[5])))
if a and a[0]=="pub": S["publication_youtube"][a[1]]=a[2]
if a: json.dump(S,open(F,"w"),ensure_ascii=False,indent=0); sys.exit()
H={f"ep{e['ep']}":e.get("heure") for e in json.load(open(os.path.join(os.path.dirname(F),"episodes.json")))}
for pf in("youtube","tiktok"):
    C={}
    print("\n"+pf); print("video   vues   gain  likes%  com.  âge(h)  vues/h sur la période  créneau")
    for v in dict.fromkeys(r["video"] for r in S["releves"] if r["plateforme"]==pf):
        r=[x for x in S["releves"] if x["plateforme"]==pf and x["video"]==v]; n=r[-1]; p=r[-2] if len(r)>1 else None
        t=D.fromisoformat(n["releve"]); q=S["publication_youtube"].get(v) if pf=="youtube" else None
        age=(t-D.fromisoformat(q)).total_seconds()/3600 if q else None
        d=(t-D.fromisoformat(p["releve"])).total_seconds()/3600 if p else None; g=n["vues"]-p["vues"] if p else None
        print(f"{v:6} {n['vues']:6} {g if p else '-':>6} {100*n['likes']/max(n['vues'],1):6.1f} {n['commentaires']:5} {f'{age:.0f}' if age is not None else '-':>7} {f'{g/d:.0f}' if d else '-':>8}  {H.get(v) or '-'}")
        if H.get(v): C.setdefault(H[v],[]).append(n['vues'])
    for k in sorted(C): print(f"créneau {k} : {len(C[k])} vidéos, {sum(C[k])/len(C[k]):.0f} vues en moyenne (âges différents, à lire avec prudence)")
