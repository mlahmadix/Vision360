# Bipo : mode d'emploi d'un épisode

## Économiser les tokens (à respecter)
- Lire seulement : ce guide, le bilan de `python3 bipo/stats.py` (pas stats.json), `config.json`, `episodes.json`, `idees.md`, `lecons.md`, puis les 4 fichiers de l'épisode le plus récent.
- NE PAS lire `moteur.py`, `sonlib.py`, `voix.py`, `voix_expressive.py`, `orchestre.py`, `autres/` ni les anciens épisodes. Pour un détail : `grep -n -A20 "^def souris" bipo/moteur.py`.
- Regrouper les images de contrôle en une seule planche, 2 contrôles visuels au plus si tout va bien.
- Pas de recherche web, sauf besoin réel.

Short vertical 1080x1920, 30 i/s, 35 à 38 secondes, moins de 90 Mo, en français, sous-titres intégrés. Public familial : rien de violent, de médical, de politique, aucune vraie personne, marque ou personnage existant. Aucune copie d'une autre chaîne.

## Si l'épisode du jour est déjà dans episodes.json
Il a été préparé d'avance : ne pas le refaire. Faire les statistiques, puis, si `youtube` vaut null et que le statut est "pret", le programmer sur YouTube (étape 5 de la tâche), noter l'identifiant et rendre compte comme d'habitude.

## Nom de la chaîne
La chaîne YouTube et le compte TikTok s'appellent maintenant « Inspecteur Bipo » (TikTok : @inspecteurbipo). Ne plus écrire l'ancien nom, Vision360, dans les vidéos, titres, descriptions ou messages. Seul le dépôt GitHub garde ce nom : ne pas modifier ses liens.

## Outil de publication
Windsor.ai publie sur YouTube et TikTok, sauf aux dates listées dans `publication_buffer` de `config.json` : ces jours-là, Buffer publie les deux à 18h depuis une autre conversation. Ne rien envoyer avec Windsor.ai à ces dates, pour éviter un doublon.

## Qualité d'image (défauts vus dans l'ép. 7, à éviter dès l'ép. 8)
- Remplir le cadre : personnages grands et centrés ; un élément de décor au premier plan en bas (table, plateau, sac) au lieu d'un sol vide. Rien d'important sous y=1560.
- Décor lisible avant d'être riche : fond simple pendant les 5 premières secondes, puis 3 à 5 objets propres au lieu, jamais en concurrence avec l'action (remplace « au moins 5 objets », 2 janvier 2027) ; 3 profondeurs (fond, milieu, premier plan), une source de lumière visible.
- Volume : ombre au sol et sur un côté des personnages, reflet léger de l'autre.
- Rien ne se chevauche par erreur : compteurs, badges et textes sur un fond calme, jamais sur une fenêtre, un tableau ou un autre texte. Aucun personnage coupé, sauf entrée ou sortie voulue.
- Effets complets : les rayons et halos vont jusqu'au bord de l'image ou s'effacent en douceur. Pas de papier ou panneau vide sans raison.
- Pas deux plans de suite avec la même pose ; mouvements avec élan et petit rebond.
- Contrôle : une image par plan, relue avec cette liste avant le rendu final.

## Début épuré (utilisateur, 2 janvier 2027 : prime sur tout le reste, dès l'ép. 11)
Ne pas refaire l'erreur de l'ép. 10 : images chargées, personnages minuscules, dispute avant le danger.
1. **0 s** : UN seul objet géant (environ la moitié de l'image) et au plus UN visage, grand et expressif. Fond simple, presque uni. Aucun groupe de personnages, aucun petit détail utile. Ép. 11 : l'addition « 1 000 € » et Bipo choqué.
2. **Avant 2 s** : le problème est dit ET montré.
3. **Dès 2 s** : l'enjeu chiffré (compteur, jauge, distance) est à l'écran et y reste.
4. **De 0 à 5 s** : deux personnages au plus. L'accusation vient après le problème, jamais à sa place.
5. **Ensuite** : une seule action importante par plan, deux personnages à la fois sauf gag de groupe, un seul texte en plus du sous-titre et du compteur.
Contrôle obligatoire avant le rendu : réduire les images de 0 s, 1 s, 2 s et 4 s à 200 px de large. Si l'on ne comprend pas le problème en un coup d'œil et sans le son, enlever des éléments et recommencer.
L'indice reste visible dès le début, mais il fait partie de l'objet ou du personnage principal : ne pas ajouter d'objet pour lui.

## Les 6 règles de chaque épisode (utilisateur, 31 décembre 2026 : priment sur tout le reste, dès l'ép. 10)
1. Accroche spectaculaire dès la première seconde : une seule image géante, comprise sans le son (modèle : le tampon 0/20 de l'ép. 9).
2. Ni présentation ni introduction.
3. Un problème immédiatement identifiable, puis un enjeu visible en permanence (chrono, jauge, distance).
4. Changements visuels réguliers : nouveau plan ou recadrage toutes les 1 à 2 s au début, puis toutes les 2 à 3 s.
5. Une fin surprenante ou amusante, logique avec l'indice.
6. Une invitation discrète à s'abonner : petite étiquette écrite à la fin (2 s environ), jamais dite à voix haute. Même chose pour l'annonce du prochain épisode.

## Règles de contenu du 28 décembre 2026 (valables sauf si les 6 règles ci-dessus disent autre chose)
- Lieux que tout le monde connaît : école, cantine, piscine, bus...
- Dès les premières secondes, une accusation ou une injustice claire ; le titre suit ce modèle : « Bipo a vidé la cantine… mais il ne mange pas ! ».
- Un vrai indice visible dès la première seconde ET dans chaque plan large. Fausse piste bienvenue. Appel à trouver l'indice avant la fin, puis chute drôle, si possible en boucle.
- Durée : 35 à 38 secondes, chute, annonce de la suite et boucle comprises (décision de l'utilisateur du 1er janvier 2027, dès l'ép. 10, remplace 40 à 50 secondes). Chute vers 30 s, puis fin rapide et boucle. Couper un suspect ou une réplique plutôt que d'accélérer les voix.
- Bipo reste le héros, mais le sujet et le lieu changent à chaque épisode : cantine, école, restaurant, bus, piscine, supermarché... Plus d'épisode sur la Lune pour l'instant.
- Début (test sur les ép. 8 à 12) : action dès la première image, première phrase de 6 mots au plus, nouveau plan ou geste fort toutes les 1 à 2 s pendant les 3 premières secondes, puis une surprise vers 5 s et une autre vers 10 s.
- Première image différente de celle de l'épisode précédent : autre lieu, autre couleur dominante, autre cadrage.
- Public familial, ados et parents compris. Ne copier ni les personnages ni les histoires d'une autre chaîne (Loupi la Boulette en particulier).
- Varier situations et ressorts d'un épisode à l'autre. Publication à 18h.

## Demandes de l'utilisateur (28 décembre 2026)
- Voix IA expressives, bruitages et musique de fond dans chaque épisode ; plus de voix Piper sauf panne.
- Des histoires qui accrochent : situation que tout le monde a vécue, problème dès la première image.

## Gagner des abonnés (demande du 28 décembre 2026, pour tout épisode créé après l'ép. 7)
1. **Accroche en 2 secondes** : la catastrophe est visible et audible dès la première image. Ni présentation, ni générique, ni « il était une fois ».
2. **Une suite à découvrir** : près de la chute, une petite étiquette écrite annonce le prochain épisode (« Demain : le bus sans chauffeur »), puis « Abonne-toi ? ». Bipo ne le dit pas. Puis l'image revient au début (boucle). La question à commenter va dans la description et dans le commentaire à épingler.
   - Choisir donc le sujet du lendemain avant d'écrire, et le noter dans le champ `suite` de `episodes.json`.
   - L'épisode suivant DOIT tenir cette promesse : lire la `suite` du dernier épisode avant de choisir le sujet. Elle passe avant la notation des sujets.
   - Si made_for_kids vaut true : annoncer la suite sans demander de s'abonner.
3. **Humour du quotidien d'abord** : environ 2 épisodes sur 3 (recette A), le reste en enquête ou en test. Garder au moins 4 sujets du quotidien dans `idees.md`.

## Choisir le sujet avec les chiffres (chaque jour, avant d'écrire)
1. Relever vues, likes, commentaires avec `stats.py add`, puis lire le bilan. Comparer à âge égal (24 h avec 24 h), jamais une vidéo d'hier avec une vidéo d'une semaine.
2. Regarder dans l'ordre : pourcentage regardé et rétention (où les gens partent), vues à 24 h, likes en %, commentaires, abonnés gagnés. Lire aussi les commentaires : une idée ou un personnage réclamé vaut un point.
3. Noter 3 sujets de `idees.md` de 0 à 3 sur : ressemblance avec ce qui marche, force de la question du titre, situation que tout le monde connaît, nouveauté. Prendre le meilleur total.
4. Environ 2 épisodes sur 3 sont du quotidien (recette A), sauf si les chiffres montrent nettement autre chose ; 1 sur 3 teste UNE nouveauté (durée, accroche, lieu, personnage ou titre).
5. Si les gens partent avant 3 s : refaire l'accroche. Au milieu : couper un suspect. Avant la fin : révéler plus tôt.
6. Mettre `lecons.md` à jour avec le niveau de confiance. Pas de conclusion forte avec peu de vidéos. Compléter `idees.md` pour garder au moins 6 sujets.
Seuls vues, likes et commentaires (déjà publics) vont dans le dépôt. Rétention, abonnés gagnés et données d'audience restent dans le compte rendu : les leçons n'en citent pas les chiffres.
Le titre et l'histoire doivent rester honnêtes : pas de promesse que la vidéo ne tient pas.

## Recette A : la catastrophe du quotidien (depuis l'ép. 7, à préférer)
1. **0 s : le problème est déjà là**, dit en moins de 10 mots, sans titre ni présentation. Gros élément visuel (pile à 1 %).
2. **Un enjeu visible en permanence** : compte à rebours réel, jauge, distance.
3. **Un obstacle ou une surprise toutes les 4 à 6 s**, chacun plus gênant que le précédent.
4. **Un silence total** juste avant ou après la réplique la plus drôle.
5. **Fausse victoire, puis chute logique** préparée par un indice visible, qui ramène à la première image (boucle).
6. Annonce de la suite (voir « Gagner des abonnés »), avec à l'écran une question simple à laquelle tout le monde peut répondre en commentaire.

## Recette B : l'enquête
1. **0-3 s : accroche** par une question ou un choc visuel, titre dans un badge rouge.
2. **3 suspects**, chacun avec un indice trompeur et une réplique drôle.
3. **Un vrai indice caché**, visible dès le début et montré à la fin.
4. **Compte à rebours 3-2-1**, tic-tac, cœur.
5. **Révélation surprenante mais logique**, puis une dernière blague, l'annonce de la suite, et retour au début (boucle).
Varier : lieu, coupable (Bipo pas deux fois de suite), type d'indice (image, son, ombre, trace), décor de jour ou de nuit. Répliques de moins de 10 mots.

## Personnages (fonctions dans moteur.py)
- `bipo` : robot rouge corail, écran bleu nuit, yeux cyan, cœur ; petite voix aiguë. Naïf, sûr de lui, gaffeur.
- `lune` : grand visage expressif. `souris` : adore le gruyère, peureuse. `hibou` : voit tout, parle peu, blasé.
- `monstre` : poilu, turquoise, cornes, yeux verts ; gentil, ne mange que de la salade.
- `narr` : narrateur, voix d'homme grave de détective. Depuis l'ép. 6, on sait que c'est un ours : `ours(c,x,y,s,t,ronfle=0..1,lid=1 endormi|0.2 éveillé,arm='down|up')`.
- `chat` : gris-bleu, snob, blasé, parle peu (« Non. »), voix grave. `chat(c,x,y,s,t,lid=0..1,look,surpris=0..1,queue)`.
- Nouveau personnage : même trait (contour bleu nuit épais, formes rondes), une fonction de plus.

## Fabrication
1. `bash bipo/setup.sh`
2. Créer `episodes/epNN` avec 4 fichiers, sur le modèle du dernier épisode (nouvelle histoire, au moins un décor neuf) :
   - `repliques.py` : L=[(id, personnage, texte, émotion)], DEBIT={id: 1.1}. Puis `python3 ../../voix_expressive.py` en arrière-plan (3 prises par réplique, environ 1 min 30 par réplique). `... id1 id2` refait des répliques, `... choix b1=2` impose une prise. Écrire l'émotion comme à un acteur. Éviter les mots anglais, mal prononcés. En cas de panne : ne pas publier avec `voix.py` (Piper) sans demander à l'utilisateur, car la licence de ces voix exige un crédit dans la description.
   - `tl.py` : chronologie et plans. Seule la partie entre `def shot` et `END=` change.
   - `draw.py` : fonction `frame(c,t,kind,name)` avec les plans et les décors propres à l'épisode.
   - `son.py` : musique avec `orchestre.py` (vrais instruments ; `o.n(instrument,note,début,durée,force)`), écrite plan par plan, plus un bruitage pour chaque action visible. Changer mélodie, tempo et instruments. Musique et bruitages baissent sous chaque réplique ; revérifier que les voix restent comprises dans `v/final.wav`.
   Un personnage ou décor réutilisable s'ajoute à la fin des personnages dans `moteur.py`, avec sa ligne ci-dessous.
3. **Avant le rendu** : `python3 draw.py still x.png 1.2 5 12 ...` et REGARDER les images de chaque plan. Rien de coupé, sous-titres lisibles (y vers 1450), rien d'important sous y=1560 ni à droite de x=930 entre y=1000 et 1560.
4. `bash ../../render.sh ../../../videos/bipo-epNN-titre.mp4`, puis regarder une planche d'images de la vidéo finie et vérifier durée et son (-14 LUFS).
5. Ne pas envoyer dans Git les dossiers v/ et out/ (déjà ignorés).

## Textes
- Titre : question ou catastrophe + emoji + `| Bipo Ép. N #shorts #animation #humour` (100 caractères au plus). Sans #shorts sur TikTok.
- Description YouTube et légende TikTok, dès l'ép. 11 : une phrase d'appel, rien d'autre. Ne JAMAIS y écrire de ligne sur la voix de synthèse ou la banque de sons (demande de l'utilisateur, 1er janvier 2027), même si les anciens épisodes en ont une.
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
Compléter `episodes.json` (dont sujet, lieu, suspects, script, suite), retirer le sujet de `idees.md`, puis lancer `python3 bipo/index.py` qui met à jour le README.
