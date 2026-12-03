# Chaîne « code de la route » : charte

## Formats
| Format | Durée | Structure |
|---|---|---|
| Quiz éclair | 15–30 s | accroche (0–2 s), question et pause avec compte à rebours (3 s), réponse animée, « tu avais bon ? » |
| Explication | 65–90 s | accroche, question avec pause, réponse animée, piège ou exception, 2e cas rapide, récap en une phrase, appel à l'action |

Rythme : un changement visuel toutes les 3 à 6 s (nouvel angle, flèche, étiquette, zoom). Pas de plan fixe de plus de 6 s.

## Leviers d'attention retenus
1. **Question avant la réponse.** Une question posée avant de montrer la réponse augmente l'attention et la mémorisation (Carpenter & Toftness, 2017). Chaque vidéo commence par une question que le spectateur tranche lui-même.
2. **Compte à rebours de 3 s.** Il pousse le spectateur à répondre et à commenter (« j'avais bon »).
3. **Manque d'information.** L'accroche annonce un piège sans le révéler : « 8 candidats sur 10 se trompent ici ». La réponse doit venir vite, avant 10 à 15 s dans un quiz court.
4. **Image parlante sans le son.** Les 3 premières secondes doivent se comprendre en muet (beaucoup regardent sans le son), d'où les sous-titres permanents.
5. **Une seule idée par vidéo.** Une règle et un piège, pas plus.
6. **Mascotte récurrente, voix off.** Un personnage original (une petite voiture avec des yeux, par exemple) réagit dans un coin de l'image : elle est surprise, elle valide, elle se trompe. Ça crée l'attachement et une identité sans que tu aies à te filmer.

## Couleurs (fixes pour toute la série)
- 🔵 Bleu `#1f63e6` : MA voiture.
- 🟢 Vert `#2ee66b` (contour blanc) : prioritaire, je passe.
- 🟠 Orange `#e8833a` : je cède, je m'arrête.
- 🔴 Rouge `#e8402f` : l'autre véhicule, le danger.
- Décor vivant mais sans bleu ni vert fluo : herbe `#5fa94a`, arbres `#2f8a3c` / `#46a447`, haies `#2f7f3a`, toits terre cuite `#d2643c` / `#e08a3c`, murs crème.
- Interface : carte blanche avec titre bleu nuit `#14213d`, légende sur fond bleu nuit avec les mots-clés en vert.

## Cadrage TikTok (1080x1920)
- Zones sûres : laisser libres environ 180 px en haut, 480 px en bas et 140 px à droite.
- Caméra derrière ma voiture, en plongée : la droite de l'écran est la droite du conducteur.

## Voitures
Modèle validé : citadine à hayon, d'après l'image de référence `voiture_reference.jpg` (style dessin plat, traits noirs).
- Grandes vitres latérales séparées par le montant central, montant arrière épais, pare-brise et lunette du hayon.
- Lignes de portières placées comme sur la référence : bord avant juste derrière la roue avant ; montant central d'un seul trait du toit jusqu'en bas ; bord arrière qui part du coin arrière de la vitre et suit l'arche de la roue arrière. Pas de trait de bas de caisse ni de trait le long du toit.
- Poignées noires sous les vitres, arches de roues foncées, ligne de capot, petits rétroviseurs couleur carrosserie.
- Phares avant blancs et feux arrière rouges qui débordent sur les côtés (les feux arrière s'allument au freinage).
- Contour noir autour de la carrosserie, des rétroviseurs et des feux (coque inversée, 0,035), pas autour des roues.

## Sources et exactitude
- Toute règle et tout panneau sont vérifiés sur les sites officiels (Légifrance pour le Code de la route, Sécurité routière, service-public.fr) avant d'écrire le script.
- Panneaux : uniquement les fichiers officiels du dossier `panneaux/` (voir `panneaux/SOURCES.md`).

## Son
- Voix off ElevenLabs : **Corentin** (`IHngRooVccHyPqB4uQkG`), modèle `eleven_multilingual_v2`, réglages stabilité 0,45, similarité 0,8, style 0,35. Horodatage des mots pour caler sous-titres et animations.
- Petits effets sonores sur les moments clés (apparition d'étiquette, « ding » de bonne réponse, clignotant, freinage).
- Sons de voitures **doux** : passage feutré (type voiture électrique), démarrage et arrêt avec fondus longs, sans crissement, sans aigus (passe-bas 3,2 kHz), crête à -14 dBFS puis volume 0,8 dans le mix. Jamais de son brutal.
- Transitions : souffle d'air doux synthétisé (bruit rose filtré, montée 0,4 s, extinction 0,7 s), calé pour que son sommet tombe sur le flash. Jamais de « whoosh » à attaque sèche (le « POC »).
- Début de séquence : petit carillon de deux notes (sol, do) à attaque douce, à la place du « boing ».
- Musique douce en fond, sous la voix.

## Mascotte Lumo (règles fixes pour toutes les vidéos)
**Orientation**
- Lumo est en bas à gauche (zone x 0–330, y 1000–1440) ; l'action se passe à sa droite.
- Corps de face ou légèrement tourné vers la droite (vers l'action), jamais vers la gauche. Caméra de la mascotte centrée, rotation de base +0,2 rad.
- Aucune étiquette ni bouton d'interface ne recouvre la mascotte.

**Regard** : il suit la narration, jamais de mouvement au hasard.
- Pas de clignement automatique, pas de balancement des pupilles, de la tête ou du corps.
- Question ou compte à rebours : yeux fixes au centre, vers le spectateur, Lumo ne bouge plus.
- Explication d'un élément (voiture, flèche, panneau, étiquette) : yeux et légère rotation de tête vers cet élément, tenus toute la phrase.
- Changement de cible uniquement au début d'une phrase, transition douce de 0,25 s puis immobile.
- Les consignes sont écrites phrase par phrase dans un tableau `CUES` : [début, cible, geste].

**Bras** (le bras côté action)
- `point` : le bras pointe l'élément ; l'angle est calculé depuis l'épaule vers la position de l'élément à l'écran.
- `thumb` : ce qu'il faut faire, pouce levé.
- `stop` : ce qu'il ne faut pas faire, bras tendu, paume ouverte « stop » et petit « non » de la tête.
- `rest` : pendant une question, bras au repos, aucun mouvement.
- Jamais de geste qui se répète en boucle.

**Panneaux**
- Ne jamais dessiner un panneau : uniquement les fichiers SVG officiels du dossier `panneaux/` (à la racine du dépôt). Si le fichier manque, le panneau n'apparaît pas.
- Rappel : AB1 = croix en X (diagonale) dans un triangle à bord rouge ; AB2 = « + » à trait vertical épais.

**Contrôle avant rendu** : une capture toutes les 2 s, et pour chacune on vérifie vers quoi regarde Lumo, vers quoi pointe son bras, et si cela correspond à la phrase du sous-titre.
