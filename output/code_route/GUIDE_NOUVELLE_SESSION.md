# Guide de reprise : chaîne TikTok « Code de la route »

Ce document contient tout ce qu'une nouvelle session Claude Code doit savoir pour produire les prochaines vidéos de la chaîne au même niveau de qualité que la vidéo de référence **« Priorité à droite »**.
À lire en entier avant de commencer, avec `CHARTE.md` (les règles fixes de la chaîne).

---

## 1. Le projet en bref

- **Chaîne TikTok** pédagogique sur le Code de la route (France), en vidéo 3D explicative, format vertical 1080x1920.
- Le créateur **n'est pas une auto-école agréée**. On n'affiche jamais de mention « officielle » ou « agréée » et on ne recopie pas de questions d'examen officielles.
- **Mascotte : Lumo**, un feu tricolore avec un visage, en bas à gauche de l'écran. Il réagit, regarde et montre ce dont parle la voix.
- **Voix off** : Corentin (ElevenLabs). Pas de présentateur filmé.
- **Formats** :
  - quiz éclair : 15–30 s ;
  - explication : 65–90 s (plus d'une minute, nécessaire pour la monétisation TikTok).
- **Vidéo de référence (validée par le créateur)** : `output/code_route/priorite_droite_long/priorite_droite_finale.mp4` (68 s). Tout nouveau sujet part de ce dossier comme modèle.
- **Plus tard** : publication programmée via OpusClip, une fois le compte TikTok de la chaîne créé et connecté à OpusClip.

## 2. Où sont les fichiers

Dépôt `ff9k8dt6bg-netizen/video-agent-skills`, branche de travail `claude/fervent-mccarthy-3dchtb`.

```
panneaux/                       SVG officiels des panneaux (AB1, AB2, AB3a, AB25) + SOURCES.md (origine et licence)
output/code_route/
  voiture_reference.jpg         image de référence du modèle de voiture
  CHARTE.md                     règles fixes : formats, couleurs, cadrage, mascotte, voitures, son, sources
  GUIDE_NOUVELLE_SESSION.md     ce document
  outils/                       scripts de contrôle (planches de captures, vérification du regard de Lumo)
  mascottes/                    planche des 3 mascottes proposées (Lumo retenu)
  voix/                         échantillons des voix testées (Corentin retenu)
  priorite_droite/              premier test court (6 s), historique
  priorite_droite_long/         VIDÉO DE RÉFÉRENCE (modèle à copier)
    script.json                 texte de la voix, découpé en séquences (id + texte)
    tts.py                      génère la voix + horodatage de chaque caractère (ElevenLabs)
    timeline.py                 transforme l'horodatage en mots, phrases, cartes de sous-titres -> timeline.js
    index.html                  TOUTE l'animation : décor 3D, voitures, Lumo, interface, sous-titres
    three.min.js                three.js r149 (local, pas de CDN)
    poppins700/800.woff2        police (locale)
    sfx.py                      effets générés avec ElevenLabs (historique) + musique
    sfx_doux.py                 sons d'interface doux synthétisés localement (souffle, carillon, pop adouci)
    mix.py                      mixage voix + effets + musique -> audio/mix.m4a
    capture.js                  capture image par image (Playwright) -> video.mp4
    audio/                      voix (*.mp3 + *.json d'horodatage), effets, musique, mix
```

## 3. Environnement cloud (déjà configuré)

- Environnement **« video-agent-skills »** (personnel). Sites autorisés :
  - `api.elevenlabs.io` ;
  - `upload.wikimedia.org` et `commons.wikimedia.org` ;
  - sources de vérification : `codes.droit.org`, `equipementsdelaroute.cerema.fr`, `www.securite-routiere.gouv.fr`, `www.service-public.gouv.fr`, `www.data.gouv.fr`, `echanges.dila.gouv.fr` ;
  - les registres de paquets (npm, PyPI…).
- **Clé ElevenLabs** : enregistrée comme secret réseau de l'environnement. Dans le code, on envoie l'en-tête `xi-api-key: proxy-injected` et le proxy remplace cette valeur par la vraie clé.
  - Ne jamais demander la clé dans le chat ni l'écrire dans un fichier.
  - Si la clé manque, utiliser l'outil `request_credential` pour l'hôte `api.elevenlabs.io`.
- **Abonnement ElevenLabs** : Creator (131 000 crédits/mois). Une vidéo de 68 s utilise environ 1 000 caractères de voix, soit environ 1 000 crédits par génération (prévoir 2 ou 3 essais) ; chaque son généré coûte en plus.
- **Outils déjà installés** : Chromium + Playwright (`require('playwright')` fonctionne directement, ne pas réinstaller), ffmpeg, Python 3 avec numpy et Pillow.

## 4. Fabrication d'une vidéo, étape par étape

On commence par copier le dossier modèle : `cp -r priorite_droite_long <nouveau_sujet>`, puis on adapte chaque étape.

### Étape 1 : vérifier la règle (obligatoire)
- Vérifier la règle sur les **sites officiels** avant d'écrire une ligne :
  - Légifrance pour le texte du Code de la route ;
  - securite-routiere.gouv.fr ;
  - service-public.fr.
- Noter les articles utilisés dans `<sujet>/SOURCES.md`, avec les citations exactes (voir `rond_point/SOURCES.md`).
- **Comment lire ces sources depuis le cloud** (Légifrance bloque les robots, ne pas chercher à contourner) :
  - articles du Code de la route : PDF de `codes.droit.org` (régénéré chaque jour depuis les données de Légifrance) :
    `curl -sSL -o route.pdf "https://codes.droit.org/PDF/Code%20de%20la%20route.pdf" && pdftotext route.pdf r.txt`, puis `grep -n "R. 415-10" r.txt` ;
  - panneaux : Instruction interministérielle sur la signalisation routière (IISR), PDF des 9 parties sur
    `equipementsdelaroute.cerema.fr` (page « Versions consolidées de 2025 des 9 parties ») ; 3e partie = intersections et priorités ;
  - securite-routiere.gouv.fr : le texte des pages est chargé par JavaScript, donc l'ouvrir avec Playwright (`page.goto` puis `innerText`) ;
  - service-public.fr a déménagé sur `service-public.gouv.fr` ;
  - en secours : données ouvertes LEGI de la DILA (`www.data.gouv.fr`, `echanges.dila.gouv.fr`).
- Si un panneau intervient, vérifier son code officiel (AB1, AB2, AB3a…) et son aspect exact.

### Étape 2 : écrire le script (`script.json`)
Structure du format explication (voir `CHARTE.md`) :

| Séquence | Durée | Contenu |
|---|---|---|
| hook | 0–5 s | accroche qui annonce un piège sans le révéler |
| question | 5–15 s | situation, question, « Tu as trois secondes. », compte à rebours |
| answer | 15–25 s | la réponse, puis la règle en une phrase |
| piege1 | 25–35 s | premier piège |
| piege2 | 35–48 s | deuxième piège ou exception |
| panneau | 48–56 s | le panneau associé, s'il y en a un |
| recap | 56 s–fin | 2 ou 3 lignes « À retenir » et appel à l'abonnement |

Phrases courtes, tutoiement, ponctuation expressive (« … », « ! », « ? »). Une seule idée par vidéo.

### Étape 3 : générer la voix
- Commande : `python3 tts.py`.
- Réglages : voix Corentin `IHngRooVccHyPqB4uQkG`, modèle `eleven_multilingual_v2`, stabilité 0,45, similarité 0,8, style 0,35, speaker boost activé.
- On passe `previous_text` / `next_text` pour garder une intonation continue entre les séquences.
- Le point d'accès `/with-timestamps` renvoie l'horodatage de chaque caractère dans `audio/<id>.json`, qui sert à caler les sous-titres, la bouche de Lumo et ses gestes.

### Étape 4 : construire la ligne de temps
- Dans `timeline.py`, adapter `OFF` : le début de chaque séquence dans la vidéo. On laisse environ 0,3 à 0,7 s entre la fin d'une séquence et le début de la suivante (les durées s'affichent à la sortie de `tts.py`).
- Adapter aussi `DUR`, la durée totale.
- Lancer `python3 timeline.py`, qui produit `timeline.js`. Il colle la ponctuation au mot précédent avec une espace insécable et coupe les sous-titres en cartes de 40 caractères au plus.
- La sortie affiche le début de chaque phrase : **noter ces temps**, ils servent pour les consignes de Lumo (étape 5).

### Étape 5 : l'animation (`index.html`)
Une seule page HTML autonome, rendue **image par image** : la page expose `window.renderAt(t)` (dessine l'instant t, de façon déterministe, sans horloge) et `window.READY` (vrai quand tout est chargé).
- **Rendu** : three.js r149 avec `ColorManagement.legacyMode=false`, sortie sRGB, tone mapping ACES et ombres douces.
- **Décor** :
  - routes `RW=3.6` et trottoirs `SW=2.6` ;
  - carrefours le long de l'axe z (`ZA=0`, `ZB=-60`, `ZC=-120`, `ZD=-185`) ;
  - maisons, haies et arbres aux couleurs de la charte.
- **Voitures** : `car(couleur)` → bleu `0x1f63e6` = MA voiture, rouge `0xe8402f` = l'autre.
  - Le modèle (citadine à hayon, d'après `voiture_reference.jpg`) comprend : vitres, lignes de portières, poignées, rétroviseurs, phares et feux, contour noir, roues qui tournent, feux stop. Détail dans `CHARTE.md`.
  - Les déplacements utilisent `path()`, `prof()` et `g.set(p, frein)`.
- **Caméra** : toujours derrière ma voiture, en plongée, pour que la droite de l'écran soit la droite du conducteur. Les scènes A à E se choisissent selon `t` dans `setScene(t)`.
- **Interface** (HTML par-dessus la 3D) :
  - carte titre en haut ;
  - étiquettes accrochées aux objets 3D (`pin()`) ;
  - sous-titres karaoké et compte à rebours ;
  - pastilles et lignes du récap ;
  - bouton « Abonne-toi » ;
  - flash blanc aux transitions.
- **Lumo** :
  - il est dessiné par une deuxième scène (`LS`, caméra `LC` de face), dans la zone écran x 0–330, y 1000–1440 (`setViewport(0,480,330,440)`).
  - `MOOD` : couleur du feu et expression selon le temps.
  - `CUES` : **une ligne par phrase** au format `[début de phrase, cible du regard, geste]` :
    - cibles : `viewer` (le spectateur), un objet 3D (`red`, `blue`, `inter`, `lane`, `sign`) ou un élément d'interface (`chips`, `r2`, `r3`) ;
    - gestes : `point` (pointer), `thumb` (pouce levé), `stop` (main « stop »), `rest` (repos).
  - `prepareCues()` calcule automatiquement la position de chaque cible à l'écran ; l'angle du bras et le regard en découlent.
- **Panneaux** : chargés **uniquement** depuis `panneaux/*.svg` (chemin relatif `../../../panneaux/AB1.svg`). La page attend leur chargement avant `READY`.

### Étape 6 : contrôle avant rendu (obligatoire, demandé par le créateur)
- **Planche générale** : `OUT=/tmp/verif node ../outils/stl.js $PWD /tmp/verif/planche.jpg $(seq -s, 0 2 66)`. Une capture toutes les 2 s, pour vérifier le cadrage, les étiquettes et les sous-titres.
- **Contrôle de Lumo** : `OUT=/tmp/verif node ../outils/verify.js $PWD /tmp/verif/lumo.jpg $(seq -s, 0 2 66)`. Pour chaque capture : gros plan sur Lumo, la cible marquée en magenta et la phrase du sous-titre.
- Pour chaque image, on vérifie que **le regard, le bras et la phrase correspondent**.
- Ouvrir les images avec l'outil de lecture et regarder vraiment : zoomer sur Lumo et sur les voitures si besoin.

### Étape 7 : sons et mixage
- `python3 mix.py` lance `sfx_doux.py` puis mixe :
  - la voix ;
  - les effets aux temps listés dans `FX` (fichier, temps, volume), à recaler sur les nouvelles phrases ;
  - la musique à 0,22, baissée automatiquement sous la voix (sidechain) ;
  - le tout normalisé à -14 LUFS.
- **Effets validés par le créateur** :
  - voitures douces (`carpass`, `engine`, `brake`, tirés du passage feutré) ;
  - souffle `swoosh` aux transitions, 0,45 s avant le flash ;
  - carillon `chime` en début de séquence ;
  - `popd` pour les étiquettes ;
  - `tick` pour le compte à rebours ;
  - `ding` pour la bonne réponse.
- **Musique** : `audio/music.mp3`, 70 s, générée par l'API musique d'ElevenLabs (voir `sfx.py`). On peut la réutiliser pour toutes les vidéos.

### Étape 8 : rendu final
```
node capture.js 30 68 > capture.log 2>&1   # 30 i/s, durée en s ; environ 11 min pour 68 s (à lancer en arrière-plan)
ffmpeg -y -i video.mp4 -i audio/mix.m4a -c:v copy -c:a aac -b:a 192k -shortest <sujet>_finale.mp4
```
- Vérifier la durée avec `ffprobe`.
- Extraire une ou deux images du MP4 final et les regarder.
- Commiter (le MP4 final avec `git add -f`), pousser, puis envoyer la vidéo au créateur.

## 5. Règles fixes à ne jamais oublier (détail dans `CHARTE.md`)

- **Couleurs** :
  - bleu = MA voiture ;
  - vert = prioritaire, je passe ;
  - orange = je cède ;
  - rouge = l'autre véhicule, le danger.
  - Décor vivant : herbe, arbres et toits en terre cuite bien marqués.
- **Zones sûres TikTok** : environ 180 px libres en haut, 480 px en bas et 140 px à droite. Aucune étiquette ni aucun bouton ne recouvre Lumo.
- **Lumo** :
  - corps de face ou tourné vers la droite (vers l'action), jamais vers la gauche ;
  - aucun mouvement aléatoire : ni clignement, ni balancement, ni geste en boucle ;
  - le regard change uniquement au début d'une phrase, avec une transition de 0,25 s, puis reste immobile ;
  - pendant une question ou un compte à rebours, il regarde le spectateur, les bras au repos ;
  - il pointe l'élément dont on parle, lève le pouce pour ce qu'il faut faire, et fait la main « stop » avec un « non » de la tête pour ce qu'il ne faut pas faire.
- **Panneaux** :
  - ne JAMAIS en dessiner un ;
  - utiliser uniquement les SVG officiels de `panneaux/`, et en ajouter au besoin (voir section 6) ;
  - rappel : AB1 = croix en **X** ; AB2 = « + » à barre verticale épaisse.
- **Exactitude** : chaque règle est vérifiée sur les sites officiels. Ne rien inventer.
- **Son** : jamais de son brutal. Pas d'attaque sèche, pas de crissement, pas d'aigus agressifs.

## 6. Ajouter un panneau officiel

1. Trouver son nom de fichier sur Wikimedia Commons (catégorie « SVG road signs in France », ex. `France_road_sign_AB3a.svg`).
2. Le télécharger dans `panneaux/` depuis `upload.wikimedia.org`.
3. **Si Wikimedia répond 429 (trop de requêtes, fréquent depuis le cloud)** :
   - récupérer le paquet npm `@road-signs/fr` (MIT, il reprend ces mêmes SVG de Wikimedia) avec `npm pack @road-signs/fr` dans un dossier vide ;
   - **lire** `dist/esm/signs.generated.js` comme du texte avec Python : chercher l'entrée dont `assets.svg` contient `France_road_sign_<CODE>.svg` et décoder le champ `svg` avec `json.loads` ;
   - **ne jamais exécuter** le code du paquet.
4. Vérifier le panneau visuellement (capture), puis l'ajouter à `panneaux/SOURCES.md` avec sa licence (CC BY-SA 3.0).

## 7. Pièges déjà rencontrés (et leurs solutions)

- **Panneau invisible dans la 3D** : Chromium refuse d'utiliser une image chargée depuis un fichier local (« canvas tainted »). Il faut lancer Chromium avec `--allow-file-access-from-files`, ce qui est déjà fait dans `capture.js` et `outils/`.
- **Décimales dans ffmpeg** : écrire `d=0.5`, jamais `d=.5` (ffmpeg refuse).
- **Sons générés presque vides** : la génération de sons d'ElevenLabs renvoie parfois des fichiers quasi silencieux. Il faut toujours mesurer le volume (`volumedetect`) et l'enveloppe avant de les utiliser.
- **Clé ElevenLabs** : la clé commence par `sk_`. L'identifiant de clé affiché dans le tableau de bord ne fonctionne pas.
- **Sous-titres** : la ponctuation isolée est collée au mot précédent ; affichage `inline` et mots joints par des espaces, sinon les espaces disparaissent.
- **Étiquettes** : limitées à `top >= 380` (sous la carte titre) et poussées hors de la zone de Lumo.
- **Repère « droite »** : si on ne comprend pas où est la droite, c'est que la caméra n'est pas derrière ma voiture. La replacer.
- **Modifications de `index.html`** : faire des remplacements ciblés et vérifiés (`assert old in s`). Un remplacement par plage trop large a déjà effacé une partie du modèle de voiture.
- **Rendu long** : lancer `capture.js` en arrière-plan et ne pas attendre activement.

## 8. Idées de prochains sujets (à vérifier sur les sites officiels avant d'écrire)

1. Le panneau « Cédez le passage » (AB3a) et le « Stop » (AB4) : quelle différence ?
2. Le rond-point : qui est prioritaire, et quel clignotant mettre ?
3. Le feu orange : s'arrêter ou passer ?
4. Le croisement sur une route étroite (panneaux de priorité de passage).
5. L'insertion sur voie rapide ou autoroute.
6. Les distances de sécurité (la règle des deux traits / deux secondes).
7. Le passage piéton : quand doit-on s'arrêter ?
8. La ligne continue et la ligne discontinue.

## 9. Message de départ à coller dans la nouvelle session

> Lis `output/code_route/GUIDE_NOUVELLE_SESSION.md` et `output/code_route/CHARTE.md` en entier. Tu travailles sur ma chaîne TikTok Code de la route. La vidéo de référence validée est `output/code_route/priorite_droite_long/`. Copie ce dossier pour chaque nouveau sujet et garde exactement le même style, la même mascotte Lumo, la même voix et les mêmes règles. Vérifie toujours la règle sur les sites officiels (Légifrance, Sécurité routière, service-public.fr) et n'utilise que les panneaux officiels du dossier `panneaux/`. Avant le rendu final, fais une capture toutes les 2 secondes et vérifie le regard et les gestes de Lumo. Prochain sujet : [à compléter].
