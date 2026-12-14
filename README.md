# Site internet — Sarah Mostfa, Avocate au Barreau de Lyon

## Le site en développement
- `index.html` — **version de travail du site** (base : maquette V3, vidéo amphithéâtre). C'est ce fichier qu'on fait évoluer désormais.
- `domaines/` — pages de chaque domaine (contentieux civil, contentieux commercial, conseil juridique), générées par `domaines/_generateur.py`, vidéos dans `assets/videos/domaines/`
- `version-hallmark/` — **nouvelle version « identité forte »** conçue avec la méthode Hallmark : fond marron glacé (la couleur du costume), pistache en signal, latte en papier, polices Gloock et Hanken Grotesk, portrait en arche placé entre « Sarah » et « Mostfa ». En ligne : https://sarahm99-bit.github.io/site-internet/version-hallmark/
- `version-portrait/` — copie du site avec le **nouveau portrait** (`assets/photos/portrait-2026.jpg` / `.webp`). En ligne : https://sarahm99-bit.github.io/site-internet/version-portrait/
  - sélecteur « Touches de marron » en bas à gauche : propositions A à E + **F « marron glacé × pistache »** (affichée par défaut) et G (variante rose pâle), lien direct avec `?t=A` … `?t=G`
- `version-graphique/` — **copie d'essai en DA mid-century / graphisme industriel** (même contenu, palette d'origine + orange brûlé et bordeaux). Générée depuis `index.html` par `version-graphique/_generateur.py` (styles dans `_style.css`) : relancer le script après chaque changement de `index.html`. En ligne : https://sarahm99-bit.github.io/site-internet/version-graphique/
  - `version-graphique/essai-1-affiche.html` — premier essai (plus affiche : orange, bordeaux, couvertures « Pantone »), gardé pour comparaison
- Aperçu en ligne : activer GitHub Pages (Settings → Pages → Deploy from a branch → `claude/wonderful-lovelace-oohxox`, dossier `/ (root)`), puis ouvrir https://sarahm99-bit.github.io/site-internet/

## Les maquettes
- `maquette site internet.html` — version 1 (fond dégradé nacré/rosé)
- `maquette site internet v2.html` — version 2 (fond photo bibliothèque floutée)
- `maquette site internet v3.html` — version 3 haut de gamme (vidéo amphithéâtre, présentation, domaines, publications, rendez-vous)
- `assets/` — photo de profil et vidéos du haut de page (`assets/videos/`, étalonnées dans la DA)

## Cartes de visite
- `cartes-de-visite/carte-visite.html` — les 4 premières propositions
- `cartes-de-visite/carte-visite-propositions.html` — 8 designs (A à H)
- `cartes-de-visite/carte-visite-fonds.html` — formats B et G, 6 fonds chacun

## Propositions (archives des pistes de design)
- `propositions site internet/accueil/` — fonds du hero, titre, phrase d'accroche, transition au scroll
- `propositions site internet/presentation/` — style de la photo, titre de la section
- `propositions site internet/logo/` — pistes de logo (en attente)
- `propositions site internet/skyline/` — skyline de Lyon (en attente)
- `propositions site internet/videos-a-garder/` — vidéos d'échecs brutes, pour les futures pages domaines

## Archives (pistes abandonnées)
- `archives/accueil/` — anciennes pistes de hero (DA 1 à 6, options 1 à 4)
- `archives/domaines/` — prototypes de mise en page des domaines

## Idées en attente
- **À régler : vidéos qui disparaissent par moments dans Firefox** (sur le Mac de Sarah, souvent juste après une mise en ligne). Piste : la mémoire cache de Firefox et le changement d'étiquette (ETag) des fichiers à chaque déploiement GitHub Pages. Solution envisagée : servir les vidéos depuis des adresses fixes (jsDelivr, épinglé sur un commit), en gardant les fichiers locaux en secours. Page de diagnostic : `version-portrait/diagnostic-video.html`.
- **Architecture** : ajouter « Honoraires » dans le menu du haut (page dédiée). La propriété intellectuelle reste dans Conseil juridique, page découpée en sections avec ancres (Rédaction contractuelle, Propriété intellectuelle, Support juridique des entreprises).
- **Section Support juridique des entreprises (idées de Sarah)** : pré-contentieux (situation tendue, litige qui se dessine : conseil sur la posture à adopter, forces et faiblesses du dossier, pistes de résolution amiable, avant que ça ne s'envenime) ; conseil sur la vie de la société (développement, faisabilité de projets, questions juridiques du quotidien) ; service juridique externalisé ponctuel pour TPE et PME qui ne veulent pas salarier un juriste ; recouvrement externalisé pour les entreprises qui ont régulièrement des impayés (ex. location de box, autres exemples à trouver), avec envoi de courriers d'avocat.
- **Vidéos des pages domaines** : échecs réservés au Contentieux commercial (choix entre bois `conseil-echecs` et noir et blanc `civil-echecs-noir-blanc` ; pièces métalliques écartées) ; livre ouvert pour le Contentieux civil ; Conseil juridique : vidéo à trouver (stylo plume, signature, pages…).
- **Textes des pages domaines** : retravailler en profondeur (répétitions), page par page : liste des thèmes, puis un texte par thème validé par Sarah, section « Comment ça se passe » ; FAQ mise de côté. Mise en page à diversifier d'une page à l'autre en gardant le haut de page actuel.
- **Honoraires** (page à créer) : présenter les modes (temps passé, forfait, abonnement, honoraire de résultat) avec ses propres mots, sans afficher de taux horaire (adapté à chaque dossier, particulier ou entreprise). Déontologie : convention d'honoraires écrite obligatoire (loi de 1971, art. 10) ; l'honoraire de résultat ne vient qu'en complément d'un honoraire fixe (pacte de quota litis interdit). Premier rendez-vous gratuit : à décider.
- **Propriété intellectuelle** : mentionner la formation continue (droit des marques, droit d'auteur, saisie-contrefaçon) sur la page Conseil juridique, ou sur une future page dédiée à la PI (à voir avec le référencement : une page par sous-domaine important).
- **Analyses et décryptages** : une seule rubrique ; chaque article porte une étiquette visible sous ou au-dessus du titre pour distinguer les analyses de jurisprudence des fiches explicatives (libellés à choisir). Une page par article.
- **Phrase d'approche** : « Éclairer vos décisions, puis défendre vos choix. » (pont entre conseil et contentieux), testée dans `version-portrait/essai.html`.
- **Domaines** : présentation plus visuelle que la liste (sans numéros) ; icônes « classiques retravaillées » à dessiner (pistes : ressources en ligne puis retouche, ou Claude Design avec un prompt à préparer). Éviter de trop appuyer le thème des échecs.
- **Référencement** : nom de domaine propre, fiche Google Business Profile, Google Search Console, titre et description par page, sitemap, données structurées « cabinet d'avocat ».
- **Moyens d'action** (future section ou page, distincte des domaines) : pré-contentieux (mises en demeure, négociations amiables), référés et procédures d'urgence, procédures d'exécution, saisies-contrefaçon.
- **SM = « Sur Mesure »** : jouer sur les initiales (mot qui se déplie dans la présentation, signature « SM — sur mesure »).
- **Section domaines** : tout fermer à l'arrivée, phrase de clôture vers le rendez-vous, lien vers les futures pages dédiées.
- **Prise de rendez-vous en ligne (Cal.com)** : maquette dans `propositions site internet/contact/rendez-vous-calcom.html` ; à brancher une fois le compte Cal.com créé (type « Premier rendez-vous », confirmation requise).
- **Page dédiée à la propriété intellectuelle** (public d'artistes, créateurs, photographes) : reprendre l'idée des couvertures colorées façon nuancier « Pantone » de `version-graphique/essai-1-affiche.html` (section Publications), avec une touche orange/bordeaux plus assumée.
