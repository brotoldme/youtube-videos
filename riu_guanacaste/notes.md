# Riu Guanacaste — mode Agent voyage — notes de production (6 déc. 2026)
Voix : **Will** (v2, tirée entre Will et Sarah à la demande « prends une des nouvelles voix », eleven_v4, même voix longue et Short). Première version Brian conservée dans `v1_brian/`. Texte v2 : parties 1 et 3 refaites sans « honest score » (1 422 car.), partie 2 et Short refaits avec Will (2 790 car. au 1er passage).
Sources : `test/collecte_riu_guanacaste_expedia.md` (fiche + site officiel Riu + recoupements). Lien affilié : https://expedia.com/affiliate/MZgOx1m
Durées : longue 2 min 35 s (154,6 s, 50 Mo, 34 scènes, 58 photos uniques) ; Short 30,2 s (7 scènes). Longue < 5 min : téléversement normal.
Scripts (Project) : `bro_is_all_over/demo_agent_voyage/rg_scenes.py`, `rg_render.py`, `rg_ids.txt` ; sorties dans le dépôt `riu_guanacaste/`.

## Angles (positifs d'abord, règle d'or)
- Longue : parc aquatique gratuit + nuits néon + plage, au Costa Rica. Titre : « Inside Riu Guanacaste Costa Rica: Water Park and Neon Nights » (style 6 « dedans », mot-clé au début, pas de point d'interrogation final).
- Short : angle différent = la boîte de nuit / les soirées néon (« A Costa Rica resort with its own nightclub? »).
- Hooks récents évités : Hyatt Ziva, Excellence Punta Cana, Grand Palladium Jamaica ; pas de hook « N piscines ».
- Aucun prix, aucune étoile, aucun nombre de piscines ou de restaurants (sources en désaccord) ; aucune photo d'enfant ; « Expedia » absent de la voix, de l'écran et des SRT (vérifié : 0 occurrence).

## Points faibles (courts, « A few tips »)
Parc aquatique un peu loin et ouvert 6 jours sur 7 ; variété de nourriture jugée limitée par quelques clients ; soins du spa sur réservation ; pas d'ascenseur.
**Aucune note personnelle ni « avis honnête »** (décision de l'utilisateur, 6 déc. 15 h 15 : on n'y est pas allé). La vidéo finit sur les avis des clients, la description de Riu (famille + soirée) et le lien.

## Contrôles (v2, voix Will)
- Découpe sur vrais silences : 0 « NO SILENCE » (longue 6+12+13, Short 6). LUFS −21,5 (longue), Short −21,3.
- Tremblement : longue 57 plans, bruit max 0,12 px rms ; un plan à 0,838 px (neon, photo 126) refait avec zoom 5 % → 0,575 px ; Short 12 plans, bruit max 0,107 px, écart max 0,514 px. Aucun plan à refaire.
- Ouverture : miniature 1,5 s ✓. Zéro « Expedia » (voix, écran, SRT). Descriptions et tags sans « review ».
- Miniatures : longue style 4 « étiquette » (photo 019, chambres swim-up, choix de l'utilisateur, source Riu « Double Room Swim-Up »), Short style 3 « panneau » (photo 121, show néon) sans nom d'hôtel, « OWN NIGHTCLUB » seulement ; photos 124 et 022 retirées (enfants dans la foule).

## Rétention (longue)
Hook : Costa Rica + parc aquatique + soirées néon dès la 1re phrase, 1re image = vue aérienne la plus forte (006). Boucle principale : enchaînement « First, the rooms… Now, the water park… the nights… the food » avec puces rouges. Rafraîchissement du milieu : eau → nuits → nourriture. Payoff : le parc aquatique et les soirées néon. Fin : avis des clients puis lien. CTA : lien affilié.

## Décision du 6 déc. 16 h 15 (utilisateur)
Short : ouverture « miniature 1,5 s » RETIRÉE à sa demande ; le Short commence directement sur la scène 1 (photo 121, show néon). La longue garde l'ouverture miniature. La miniature YouTube du Short se pose quand même.
