# Bipo : mode d'emploi d'un épisode

## Économiser les tokens (à respecter)
- Lire seulement : ce guide, le bilan de `python3 bipo/stats.py` (pas stats.json), `config.json`, `episodes.json`, `idees.md`, `lecons.md`, puis les 4 fichiers de l'épisode le plus récent.
- NE PAS lire `moteur.py`, `sonlib.py`, `voix.py`, `autres/` ni les anciens épisodes. Pour un détail : `grep -n -A20 "^def souris" bipo/moteur.py`.
- Regrouper les images de contrôle en une seule planche, 2 contrôles visuels au plus si tout va bien.
- Pas de recherche web, sauf besoin réel.

Short vertical 1080x1920, 30 i/s, 35 à 45 s, en français, sous-titres intégrés. Public familial : rien de violent, de médical, de politique, aucune vraie personne, marque ou personnage existant. Aucune copie d'une autre chaîne.

## Deux épisodes par jour (10:00 et 17:00, heure de Paris)
- Chaque épisode a dans `episodes.json` une `date` ET une `heure` ("10:00" ou "17:00"). Un seul épisode par créneau.
- Les deux épisodes d'un même jour changent de lieu, de coupable et de type d'indice.
- Le bilan de `stats.py` donne la moyenne par créneau. Comparer les créneaux à âge égal, et seulement à partir de 5 épisodes chacun.

## Choisir le sujet avec les chiffres (avant chaque épisode)
1. Relever vues, likes, commentaires avec `stats.py add`, puis lire le bilan. Comparer à âge égal (24 h avec 24 h), jamais une vidéo d'hier avec une vidéo d'une semaine.
2. Regarder dans l'ordre : pourcentage regardé et rétention (où les gens partent), vues à 24 h, likes en %, commentaires, abonnés gagnés. Lire aussi les commentaires : une idée ou un personnage réclamé vaut un point.
3. Noter 3 sujets de `idees.md` de 0 à 3 sur : ressemblance avec ce qui marche, force de la question du titre, situation que tout le monde connaît, nouveauté. Prendre le meilleur total.
4. Environ 2 épisodes sur 3 suivent la formule gagnante, 1 sur 3 teste UNE nouveauté (durée, accroche, lieu, personnage ou titre).
5. Si les gens partent avant 3 s : refaire l'accroche. Au milieu : couper un suspect. Avant la fin : révéler plus tôt.
6. Mettre `lecons.md` à jour avec le niveau de confiance. Pas de conclusion forte avec peu de vidéos. Compléter `idees.md` pour garder au moins 10 sujets.
Seuls vues, likes et commentaires (déjà publics) vont dans le dépôt. Rétention, abonnés gagnés et données d'audience restent dans le compte rendu : les leçons n'en citent pas les chiffres.
Le titre et l'histoire doivent rester honnêtes : pas de promesse que la vidéo ne tient pas.

## Recette
1. **0-3 s : accroche** par une question ou un choc visuel, titre dans un badge rouge.
2. **3 suspects**, chacun avec un indice trompeur et une réplique drôle.
3. **Un vrai indice caché**, visible dès le début et montré à la fin.
4. **Compte à rebours 3-2-1**, tic-tac, cœur.
5. **Révélation surprenante mais logique**, puis une dernière blague qui ramène au début (boucle).
Varier : lieu, coupable (Bipo pas deux fois de suite), type d'indice (image, son, ombre, trace), décor de jour ou de nuit. Répliques de moins de 10 mots.

## Personnages (fonctions dans moteur.py)
- `bipo` : robot rouge corail, écran bleu nuit, yeux cyan, cœur ; petite voix aiguë. Naïf, sûr de lui, gaffeur.
- `lune` : grand visage expressif. `souris` : adore le gruyère, peureuse. `hibou` : voit tout, parle peu, blasé.
- `monstre` : poilu, turquoise, cornes, yeux verts ; gentil, ne mange que de la salade.
- `narr` : narrateur, voix d'homme grave de détective.
- Nouveau personnage : même trait (contour bleu nuit épais, formes rondes), une fonction de plus.

## Fabrication
1. `bash bipo/setup.sh`
2. Créer `episodes/epNN` avec 4 fichiers, sur le modèle du dernier épisode (nouvelle histoire, au moins un décor neuf) :
   - `repliques.py` : la liste L. Puis `python3 ../../voix.py` crée les voix et affiche ce qu'un logiciel comprend ; `python3 ../../voix.py id1 id2` refait celles qui sont mal comprises.
   - `tl.py` : chronologie et plans. Seule la partie entre `def shot` et `END=` change.
   - `draw.py` : fonction `frame(c,t,kind,name)` avec les plans et les décors propres à l'épisode.
   - `son.py` : musique et bruitages (changer mélodie, tempo et ambiance).
   Un personnage ou décor réutilisable s'ajoute à la fin des personnages dans `moteur.py`, avec sa ligne ci-dessous.
3. **Avant le rendu** : `python3 draw.py still x.png 1.2 5 12 ...` et REGARDER les images de chaque plan. Rien de coupé, sous-titres lisibles (y vers 1450), rien d'important sous y=1560 ni à droite de x=930 entre y=1000 et 1560.
4. `bash ../../render.sh ../../../videos/bipo-epNN-titre.mp4`, puis regarder une planche d'images de la vidéo finie et vérifier durée et son (-14 LUFS).
5. Ne pas envoyer dans Git les dossiers v/ et out/ (déjà ignorés).

## Textes
- Titre : question + emoji + `| Bipo Ép. N #shorts #animation #humour` (100 caractères au plus). Sans #shorts sur TikTok.
- Description : une phrase d'appel, puis obligatoirement : `Voix de synthèse : Piper, données SIWIS (CC BY 4.0) et UPMC (CC BY-SA 4.0)`
- Si `made_for_kids` vaut true dans config.json : remplacer tout appel à commenter par « Dis-le à voix haute ! ».

## API du moteur (`from moteur import *`)
c = contexte cairo, t = temps en s, (x,y) = pieds du personnage, s = taille (1 = environ 450 px pour Bipo).
- `bipo(c,x,y,s,t,mood='ok|det|oh|sad|happy',arm=(g,d) parmi 'down up point hip head',hat=True,lou=False,charge=0..1,look=(x,y),lean=0,dust=False)` (dust = poussière de Lune, indice de l'ép. 4)
- `souris(c,x,y,s,t,scared=0,bond=0)` `hibou(c,x,y,s,t,look)` `monstre(c,x,y,s,t,look,leaf=True,arm='up|down')` `lune(c,x,y,R,t,mood='sad|happy',patch=0..1)` (la Lune est toujours dessinée croquée ; patch=1 la répare)
- Décor : `night(c,t)` `stars` `tree(c,x,y,s,couleur)` `spot(c,x,y,a)` `grad(c,y0,y1,rgb1,rgb2)`
- Texte : `badge(c,texte,y,taille,couleur_hex)` `txt(c,texte,x,y,taille,rgb)` ; sous-titres : `caps(c,t)`
- Formes : `ell rr poly limb eyes mou glow spark`, `fs(c,rgb,épaisseur)` remplit et trace ; `h('rrggbb')` donne un rgb
- Mouvement : `ez(x)` doux, `back(x)` rebond, `zoom(c,z,x,y)` ; `mouth(nom,t)` ouvre la bouche avec la voix
- Son : `mar piz box vib low noise filt`, `add(piste,son,temps,gain,pan)`

## Après l'épisode
Compléter `episodes.json` (dont sujet, lieu, suspects, script), retirer le sujet de `idees.md`, puis lancer `python3 bipo/index.py` qui met à jour le README.
