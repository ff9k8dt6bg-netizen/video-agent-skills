# Style ech0.game (mythes racontés, 2D cartoon dans des décors 3D)

Mesuré sur un short de référence (102,6 s, 44 plans).

## Image
- Personnages 2D cartoon : grosse tête ronde, contour sombre épais, cel-shading (un seul ton d'ombre), petit corps, membres fins.
- Décors 3D low-poly éclairés : feu et braises, rayon de lune, brouillard, neige, temples. Profondeur de champ sur les gros plans.
- Palettes par scène : intérieur chaud (bougies, braseros) contre nuit bleue, et ciel pêche ou orangé en extérieur.
- Caméra : lents travellings avant et latéraux. Gros plans visage alternés avec des plans larges.

## Montage
- Un plan toutes les 2,3 s en moyenne (44 coupes en 102 s), coupes franches, accent sonore sur environ 30 % des coupes.
- Accroche « spoiler » dans les 2 premières secondes, appel à commenter à la fin (« Dis-moi en commentaire… »).

## Sous-titres
- 2 à 3 mots à la fois, police sans-serif très grasse (type Poppins ExtraBold), blancs, mot-clé en jaune (#ffd23c).
- Contour sombre fin et ombre portée, centrés vers 73 % de la hauteur.

## Son
- Voix off narrative au premier plan, musique d'ambiance discrète (médiane environ -26,5 dB), effets de foley (feu, vent, impacts).

## Implémentation (exemple dans output/icare)
- Décors three.js r149 rendus en WebGL headless (SwiftShader), ACES et sRGB, ombres PCF, sprites additifs pour les halos et les flammes.
- Personnages en SVG au-dessus de l'image : position et échelle obtenues en projetant un point d'ancrage 3D, pour suivre les mouvements de caméra.
- Flou CSS sur le canvas pour imiter la profondeur de champ des gros plans.
