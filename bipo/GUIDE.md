# Bipo : mode d'emploi d'un épisode

Short vertical 1080x1920, 30 i/s, 45 à 60 s, en français, sous-titres intégrés. Public familial : rien de violent, de médical, de politique, aucune vraie personne, marque ou personnage existant. Aucune copie d'une autre chaîne.

## Recette
1. **0-3 s : accroche** par une question ou un choc visuel, titre dans un badge rouge.
2. **3 suspects**, chacun avec un indice trompeur et une réplique drôle.
3. **Un vrai indice caché**, visible dès le début et montré à la fin.
4. **Compte à rebours 3-2-1**, tic-tac, cœur.
5. **Révélation surprenante mais logique**, puis une dernière blague qui ramène au début (boucle).
Varier : lieu, coupable (Bipo pas deux fois de suite), type d'indice (image, son, ombre, trace), décor de jour ou de nuit. Répliques de moins de 10 mots.

## Personnages (fonctions dans episodes/ep04/draw.py)
- `bipo` : robot rouge corail, écran bleu nuit, yeux cyan, cœur ; petite voix aiguë. Naïf, sûr de lui, gaffeur.
- `lune` : grand visage expressif. `souris` : adore le gruyère, peureuse. `hibou` : voit tout, parle peu, blasé.
- `monstre` : poilu, turquoise, cornes, yeux verts ; gentil, ne mange que de la salade.
- `narr` : narrateur, voix d'homme grave de détective.
- Nouveau personnage : même trait (contour bleu nuit épais, formes rondes), une fonction de plus.

## Fabrication
1. `bash bipo/setup.sh`
2. Copier `episodes/ep04` en `episodes/epNN`. C'est un modèle : réécrire l'histoire, les plans et au moins un décor, ne pas changer seulement les mots.
   - `voices.py` : répliques (liste L). `python3 voices.py` les crée et affiche ce qu'un logiciel comprend ; `python3 voices.py id1 id2` refait celles qui sont mal comprises. Éviter « elle est carrée » et autres mots avalés.
   - `tl.py` : chronologie et plans. `draw.py` : décors, plans (`frame`), sous-titres. `son.py` : musique et bruitages originaux (changer la mélodie et le tempo).
3. **Avant le rendu** : `python3 draw.py still x.png 1.2 5 12 ...` et REGARDER les images de chaque plan. Rien de coupé, sous-titres lisibles (y vers 1450), rien d'important sous y=1560 ni à droite de x=930 entre y=1000 et 1560.
4. `bash ../../render.sh ../../../videos/bipo-epNN-titre.mp4`, puis regarder une planche d'images de la vidéo finie et vérifier durée et son (-14 LUFS).
5. Ne pas envoyer dans Git les dossiers v/ et out/ (déjà ignorés).

## Textes
- Titre : question + emoji + `| Bipo Ép. N #shorts #animation #humour` (100 caractères au plus). Sans #shorts sur TikTok.
- Description : une phrase d'appel, puis obligatoirement : `Voix de synthèse : Piper, données SIWIS (CC BY 4.0) et UPMC (CC BY-SA 4.0)`
- Si `made_for_kids` vaut true dans config.json : remplacer tout appel à commenter par « Dis-le à voix haute ! ».

## Idées
- Ép. 5 : « Qui a mangé la Lune en gruyère ? » Tout accuse la souris, mais elle est innocente.
- « Qui a éteint le Soleil ? » · « Qui ronfle dans la forêt ? » (enquête aux bruits) · « Qui a mis Bipo à l'envers ? » · « Qui a volé la voix du hibou ? » · « Qui a mangé la salade du monstre ? » · « Qui se cache dans la photo ? »
