# Riu Guanacaste — mode Agent voyage — notes de production (6 déc. 2026)
Voix : Brian (tirée au hasard, eleven_v4, même voix longue et Short) · 2 790 caractères (longue 2 337 en 3 appels ; Short 453, 1 appel).
Sources : `test/collecte_riu_guanacaste_expedia.md` (fiche + site officiel Riu + recoupements). Lien affilié : https://expedia.com/affiliate/MZgOx1m
Durées : longue 2 min 39 s (159,1 s, 51,8 Mo, 36 scènes, 62 photos uniques) ; Short 30,1 s (7 scènes). Longue < 5 min : téléversement normal.
Scripts (Project) : `bro_is_all_over/demo_agent_voyage/rg_scenes.py`, `rg_render.py`, `rg_ids.txt` ; sorties dans le dépôt `riu_guanacaste/`.

## Angles (positifs d'abord, règle d'or)
- Longue : parc aquatique gratuit + nuits néon + plage, au Costa Rica. Titre : « Inside Riu Guanacaste Costa Rica: Water Park and Neon Nights » (style 6 « dedans », mot-clé au début, pas de point d'interrogation final).
- Short : angle différent = la boîte de nuit / les soirées néon (« A Costa Rica resort with its own nightclub? »).
- Hooks récents évités : Hyatt Ziva, Excellence Punta Cana, Grand Palladium Jamaica ; pas de hook « N piscines ».
- Aucun prix, aucune étoile, aucun nombre de piscines ou de restaurants (sources en désaccord) ; aucune photo d'enfant ; « Expedia » absent de la voix, de l'écran et des SRT (vérifié : 0 occurrence).

## Points faibles (courts, vers la fin, « A few tips »)
Parc aquatique un peu loin et ouvert 6 jours sur 7 (Riu + avis) ; variété de nourriture jugée limitée par quelques clients ; soins du spa sur réservation ; pas d'ascenseur. Note honnête : 8/10 (clients : 8,4/10, 1 196 avis).

## Contrôles
- Découpe voix sur vrais silences : 56/56 coupes avec silence trouvé (longue 7+12+14, Short 6), aucune « NO SILENCE ». Pauses naturelles ≤ 0,6 s entre phrases ; 0,7 s entre parties ; fin 1,3 s (longue) / 1,0 s (Short, pour atteindre 30 s). LUFS −21,2 (longue), −21,3 (Short).
- Tremblement des photos (`mesure_tremblement.py`) : longue 60 plans, bruit max 0,11 px rms, écart max 0,784 px, 0 à refaire ; Short 12 plans, bruit max 0,127 px rms, écart max 0,597 px, 0 à refaire. Aucune petite source (toutes ≥ 2000 px).
- Ouverture : miniature 1,5 s ✓ (longue et Short, planche de contrôle vue à 0/1,2/1,4/1,7 s).
- Miniatures : longue style 4 « étiquette » (photo 078, parc aquatique), Short style 2 « pile » (photo 062, boîte de nuit) ; drapeau du Costa Rica ; texte rouge #FF2E3B ; photos Expedia seulement ; l'image du Short n'est pas celle de la longue.
- Écart connu : mon exemplaire de `miniature_styles.py` n'a que les styles 1 à 6 (le style 9 « revue » n'est pas dans le tirage).

## Rétention (longue)
Hook : phrase 1 (Costa Rica + parc aquatique + soirées néon) et 1re image = photo aérienne la plus spectaculaire (006). Boucle principale : « stay to the end for my honest score » à 0:12. Rafraîchissement du milieu : passage eau → nuits → nourriture avec changement de puce (chip) toutes les 10–20 s. Payoff : « my honest score » à 2:30. Fin : lien en description. CTA : lien affilié.
