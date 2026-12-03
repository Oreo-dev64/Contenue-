# Vidéos TikTok — fournisseur 19 €

## Style visuel (consigne de l'utilisateur)
- Toujours garder le style des premières vidéos (Kevin, Le calcul, 3 erreurs, Le jeu) :
  fond noir / vert lime (#C6FF3D) / bleu électrique (#2F47FF) / crème, typo Archivo Black,
  motion design énergique, 3D (texte extrudé, cartes, colis), floods et wipes, HUD caméra,
  sous-titres TikTok surlignés en vert.
- Ne PAS faire de style « luxe » (noir & or, serif élégant, rythme lent) comme la vidéo Dior,
  même pour des articles de luxe.

## Format « storytime 3D » (vidéo 20, `video/src_ville.html`)
- Format à garder en tête pour les prochaines demandes (selon la demande) : histoire racontée en voix off,
  ville 3D low-poly en blocs (three.js), personnages en blocs animés (Kevin = casquette rouge, moi = cheveux bruns),
  plans de caméra courts, sous-titre jaune mot par mot, « huss » à chaque coupe, musique de fond originale
  synthétisée, gags viraux (freeze + scratch sur le prix, bulles « ?! », cartes « LE LENDEMAIN »).
- Durée ~40 s. Réutiliser `src_ville.html` comme base (ville, personnages, caméra, sous-titres, musique).
- Référence aimée par l'utilisateur (vidéo « HUSS » basket, 66 s) : c'est LE format à reprendre — ton drôle,
  « huss » très présents (son + texte « HUSS! » à l'écran), plans très courts, décors variés (salon, boulangerie,
  rue, terrain), gros plans d'objets. Musique : originale synthétisée dans le même esprit (≈140–145 BPM,
  bounce trap léger/ludique, mineur autour de ré/la), jamais copiée.

## NOUVEAU FORMAT PAR DÉFAUT (déc. 2026) — « arcade pixel » (3 vidéos de référence envoyées par l'utilisateur)
Prioritaire sur les styles ci-dessus pour les prochaines vidéos TikTok, sauf demande contraire.
- Look : ciel étoilé bleu nuit, sol en grille néon bleue, faisceaux de lumière qui balaient, typo pixel
  (blanc, mots clés en jaune/vert), texte qui s'écrit lettre par lettre avec curseur « _ », étiquettes pixel
  (jaune, vert, violet, rose), rayons « sunburst » sur les révélations, petits emojis pixel.
- Personnage pixel-art (moi) en bas au centre, qui réagit : pointe les cartes, lève le bras, « ? » / « ! » au-dessus.
  Personnage original (ne pas copier celui des références).
- Vraies photos de l'utilisateur dans des cartes blanches (style polaroïd), légèrement inclinées.
- Format A « Comment je les touche à ce prix ? » : photo de l'article + étiquette prix → « je t'explique »
  → fournisseur à l'étranger (globe → avion → maison), vente en lot (cartons) → « là-bas / chez nous »
  (barres de prix) → « chez eux / chez nous » (photo + sunburst) → cadenas « mes fournisseurs » →
  « ils sont dans mon groupe privé » → bouton violet néon « LIEN EN BIO » + flèches ▲▲▲.
- Format B « Un seul est vrai » (quiz legit check) : 2 photos gauche/droite, chrono 3-2-1, révélation, puis
  N critères (logo, étiquette, cordons, poches…) : carte VRAI (fond vert, cadre « LEGIT ✓ ») vs FAUX (rose,
  « 1:1 », ✗) avec légende sous chaque photo, score en haut (0/N, « +1 ») → « Alors… t'en avais combien ? ?/N,
  écris ton score en commentaire » → « il se revend … » → « mon groupe privé » + « LIEN EN BIO » / « écris-moi EN DM ».
- Ne jamais affirmer qu'un article du fournisseur est authentique.
- Pas de musique de fond dans ce format : bruitages seuls (voix + SFX).
- Format A, explication validée : « Mon fournisseur bosse avec des magasins. Il récupère leurs déstockages,
  en gros lots. Du coup, il touche les pièces à prix cassé. » (pas de « du vrai »).

## Production
- Moteur commun : `video/lib.js` ; une page par vidéo `video/src_<nom>.html`.
- Voix off : ElevenLabs, voix « Hugo – Punchy French Creator » (3Tp5mYhT9wrfnry9pzvV), modèle eleven_v4.
- Timings : transcription Scribe -> `video/words/<nom>.json`.
- Build : `node build.mjs src_<nom>.html <nom>.html` ; rendu : `node render.mjs <nom>.html <nom>.mp4 60 4 4` ;
  mix : `./mixv.sh <nom> voix_<nom>.mp3 <durée>`.
- Prix du fournisseur : 19 € (fournisseur + groupe privé), mais NE PLUS l'annoncer dans les vidéos
  (ni voix, ni texte, ni carte de fin) : le prix se découvre sur le Discord via le lien en bio.
  Phrase de fin (voix) : « Pour récupérer le fournisseur, c'est sur le Discord en bio. »
  Carte de fin = « ? » + « DISCORD EN BIO » (EndCard cta), sans prix. Pas de musique (l'utilisateur l'ajoute). Livrer en 60 fps.

## Livraison (consigne de l'utilisateur)
- Envoyer UN seul fichier par vidéo : la version `_final` (voix + bruitages). Ne pas envoyer `_voix_seule` ni de doublon.
- Faire toutes les vidéos demandées en amont, puis les envoyer toutes ensemble dans un seul envoi, une fois terminées.
- Ne jamais inventer de prix d'achat : les demander à l'utilisateur.

## Ressources
- Google Drive de l'utilisateur (connecteur Google Drive) : rushs, photos, fichiers texte d'infos. À consulter
  (search_files / list_recent_files) AVANT chaque demande de vidéos et y puiser en priorité.
- Compte TikTok de l'utilisateur : @sidorf.kv ; concurrent de référence : @dedewrep (TikTok inaccessible depuis
  la session : demander des enregistrements/captures dans le Drive pour l'analyser).

## Stratégie contenu (déc. 2026 — compte limité ~250 vues)
- Varier les formats (pas que de l'arcade pixel ni que de la vente) : alterner vidéos utiles SANS pub
  (vendre sur Vinted, photos, prix, erreurs de débutant) et vidéos promo ; viser ~2 utiles pour 1 promo.
- Limiter « 1:1 », « fournisseur », comparaisons de prix agressives et « lien en bio » : pas dans chaque vidéo.
- Hook visuel dès la 1re seconde (mouvement / texte choc avant la voix). Tester aussi 15–25 s en plus des ~40 s.
- Utiliser la voix de l'utilisateur dès qu'il envoie un audio (aligner avec align.py + son texte).
- Rappeler à l'utilisateur d'activer l'étiquette « contenu généré par IA ».

## Erreurs déjà faites — à vérifier AVANT chaque rendu
- `wt()` : vérifier les occurrences et la casse. Majuscule = début de phrase : utiliser le flag '' (sensible à la casse)
  pour « Pour », « Moi », « Plus », « Et », « Vie », « Trente-cinq »… (sinon « pour vingt-cinq », « moi, »,
  « plus grosses » sont pris). Compter les occurrences de « un », « cent », « trente », « fournisseur »… Toujours
  afficher `window.__T` (et les temps par article) et contrôler chaque valeur avant le rendu.
- `buildAudio` ne voit que les variables globales : ne jamais y utiliser une constante déclarée dans `init()`
  (ex. STEPS) → tester `node render.mjs page.html x.mp4 --audio` avant le rendu complet.
- Voix avec [laughs] : align.py se décale → utiliser les timings mot par mot renvoyés par ElevenLabs.
- BIP : placer le bip sur le blanc mesuré après « fils de… » (RMS), pas sur le timing théorique.
- Captures Vinted : ne pas montrer le titre de l'annonce s'il contient « Vrai »/« authentique » → recadrer sur le prix.
- Police pixel (PX) : pas de capitales accentuées → passer par `pxs()` (déjà fait dans PType/PTag/PButton/PSay).
- Mise en page pixel : la tête du perso est vers y≈1265 → rien en dessous de y≈1200 ; titres longs ≤ 18 caractères
  par ligne (sinon taille 38–42 ou retour à la ligne « | ») ; les étiquettes prix ne doivent pas cacher le tag de la carte.
- Pas d'effet « feu » (rayons jaune/orange en dégradé) ; panneaux vert/rose cachés hors des scènes de verdict.
- Vérifier les stills (contact sheet) de CHAQUE scène avant le rendu final ; rendus en série, pas en parallèle.
