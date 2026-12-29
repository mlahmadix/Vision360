"""Met à jour README.md à partir de episodes.json"""
import json,os
R=os.path.dirname(os.path.abspath(__file__)); E=json.load(open(R+"/episodes.json"))
o=["# Inspecteur Bipo","","Dessins animés courts. Série principale : **Bipo**.","","| Ép. | Titre | Date | Sujet | Vidéo | YouTube |","|---|---|---|---|---|---|"]
for e in E:
    v=f"[fichier]({e['video']})" if e.get("video") else "à ajouter"
    y=f"[voir](https://www.youtube.com/shorts/{e['youtube']})" if e.get("youtube") else ""
    o.append(f"| {e['ep']} | {e['titre']} | {e['date']} | {e.get('sujet','')} | {v} | {y} |")
o+=["","Hors série : [Ton frigo à 3h du mat](videos/ton-frigo-a-3h-du-mat.mp4) ([YouTube](https://www.youtube.com/shorts/cKuKHg8unps)), sources dans `autres/frigo`.","","- Mode d'emploi : `bipo/GUIDE.md`","- Sujets à venir : `bipo/idees.md`","- Scripts : `bipo/episodes/epNN/repliques.py`","","Voix de synthèse : Qwen3-TTS (Apache 2.0) depuis l'ép. 7 ; avant, Piper, données SIWIS (CC BY 4.0) et UPMC (CC BY-SA 4.0). Musique depuis l'ép. 7 : FluidR3 (MIT)."]
open(R+"/../README.md","w").write("\n".join(o)+"\n")
