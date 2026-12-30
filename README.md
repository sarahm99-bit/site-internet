# Site internet — Sarah Mostfa, Avocate au Barreau de Lyon

## Le site
- `version-portrait/` : page principale (`index.html`) et page Honoraires. En ligne : https://sarahm99-bit.github.io/site-internet/version-portrait/
- `domaines/` : Contentieux civil, Contentieux commercial, Conseil. Pages générées par `domaines/_generateur.py`, comme Honoraires et les publications.
- `publications/` : « Analyses et décryptages » et les articles (textes sources dans `publications/_sources/`).
- `assets/` : photos et vidéos utilisées par le site.
- `index.html` (racine) : ancienne version du site, encore affichée à l'adresse principale. À remplacer à l'ouverture.

## Suivi et outils
- `SUIVI.md` : décisions et reste à faire. `PRODUCT.md` : le cabinet. `CLAUDE.md` : règles de travail.
- `outils/` : contrôle automatique du site.

## Propositions en attente d'une décision (`propositions site internet/`)
- `choisir-police-et-blocs.html` et `couleurs-des-trois-blocs.html` : style et couleurs des trois blocs de l'accueil
- `image-accueil.html` : image d'accueil claire ou assombrie
- `image-ou-video.html` et `images-figees/` : images fixes ou vidéos sur les pages domaines
- `contact/` : prise de rendez-vous en ligne (Cal.com)
- `logo/` et `skyline/` : pistes de logo et skyline de Lyon
- `videos-a-garder/` : vidéos brutes
- `diagnostic-video.html` : test pour les vidéos qui disparaissent dans Firefox

## Cartes de visite
- `cartes-de-visite/` : 4 premières propositions, 8 designs (A à H), formats B et G avec 6 fonds

## Archives (`archives/`, choix tranchés, rien n'est utilisé par le site)
- `maquettes/` : versions 1, 2 et 3
- `version-graphique/`, `version-hallmark/` : anciennes directions artistiques
- `version-portrait/`, `domaines/` : copies des pages avant chaque grand changement
- `propositions/`, `accueil/` : anciennes pistes de mise en page, d'animations et de polices
- `assets/` : photo et vidéos que le site n'utilise plus
- Les scripts `.py` archivés sont gardés pour mémoire : leurs chemins n'ont pas été adaptés.

## Idées en attente
- **À régler : vidéos qui disparaissent par moments dans Firefox** (sur le Mac de Sarah, souvent juste après une mise en ligne). Piste : la mémoire cache de Firefox et le changement d'étiquette (ETag) des fichiers à chaque déploiement GitHub Pages. Solution envisagée : servir les vidéos depuis des adresses fixes (jsDelivr, épinglé sur un commit), en gardant les fichiers locaux en secours. Page de diagnostic : `propositions site internet/diagnostic-video.html`.
- **Architecture** : ajouter « Honoraires » dans le menu du haut (page dédiée). La propriété intellectuelle reste dans Conseil juridique, page découpée en sections avec ancres (Rédaction contractuelle, Propriété intellectuelle, Support juridique des entreprises).
- **Section Support juridique des entreprises (idées de Sarah)** : pré-contentieux (situation tendue, litige qui se dessine : conseil sur la posture à adopter, forces et faiblesses du dossier, pistes de résolution amiable, avant que ça ne s'envenime) ; conseil sur la vie de la société (développement, faisabilité de projets, questions juridiques du quotidien) ; service juridique externalisé ponctuel pour TPE et PME qui ne veulent pas salarier un juriste ; recouvrement externalisé pour les entreprises qui ont régulièrement des impayés (ex. location de box, autres exemples à trouver), avec envoi de courriers d'avocat.
- **Vidéos des pages domaines** : échecs réservés au Contentieux commercial (choix entre bois `conseil-echecs` et noir et blanc `civil-echecs-noir-blanc` ; pièces métalliques écartées) ; livre ouvert pour le Contentieux civil ; Conseil juridique : vidéo à trouver (stylo plume, signature, pages…).
- **Textes des pages domaines** : retravailler en profondeur (répétitions), page par page : liste des thèmes, puis un texte par thème validé par Sarah, section « Comment ça se passe » ; FAQ mise de côté. Mise en page à diversifier d'une page à l'autre en gardant le haut de page actuel.
- **Honoraires** (page à créer) : présenter les modes (temps passé, forfait, abonnement, honoraire de résultat) avec ses propres mots, sans afficher de taux horaire (adapté à chaque dossier, particulier ou entreprise). Déontologie : convention d'honoraires écrite obligatoire (loi de 1971, art. 10) ; l'honoraire de résultat ne vient qu'en complément d'un honoraire fixe (pacte de quota litis interdit). Premier rendez-vous gratuit : à décider.
- **Propriété intellectuelle** : mentionner la formation continue (droit des marques, droit d'auteur, saisie-contrefaçon) sur la page Conseil juridique, ou sur une future page dédiée à la PI (à voir avec le référencement : une page par sous-domaine important).
- **Analyses et décryptages** : une seule rubrique ; chaque article porte une étiquette visible sous ou au-dessus du titre pour distinguer les analyses de jurisprudence des fiches explicatives (libellés à choisir). Une page par article.
- **Phrase d'approche** : « Éclairer vos décisions, puis défendre vos choix. » (pont entre conseil et contentieux), testée dans `archives/version-portrait/essai.html`.
- **Domaines** : présentation plus visuelle que la liste (sans numéros) ; icônes « classiques retravaillées » à dessiner (pistes : ressources en ligne puis retouche, ou Claude Design avec un prompt à préparer). Éviter de trop appuyer le thème des échecs.
- **Référencement** : nom de domaine propre, fiche Google Business Profile, Google Search Console, titre et description par page, sitemap, données structurées « cabinet d'avocat ».
- **Moyens d'action** (future section ou page, distincte des domaines) : pré-contentieux (mises en demeure, négociations amiables), référés et procédures d'urgence, procédures d'exécution, saisies-contrefaçon.
- **SM = « Sur Mesure »** : jouer sur les initiales (mot qui se déplie dans la présentation, signature « SM — sur mesure »).
- **Section domaines** : tout fermer à l'arrivée, phrase de clôture vers le rendez-vous, lien vers les futures pages dédiées.
- **Prise de rendez-vous en ligne (Cal.com)** : maquette dans `propositions site internet/contact/rendez-vous-calcom.html` ; à brancher une fois le compte Cal.com créé (type « Premier rendez-vous », confirmation requise).
- **Page dédiée à la propriété intellectuelle** (public d'artistes, créateurs, photographes) : reprendre l'idée des couvertures colorées façon nuancier « Pantone » de `archives/version-graphique/essai-1-affiche.html` (section Publications), avec une touche orange/bordeaux plus assumée.
