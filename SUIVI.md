# Où on en est (dernière mise à jour : 29 décembre 2026)

## État du site
- **Version principale** : `version-portrait/index.html`, en ligne sur https://sarahm99-bit.github.io/site-internet/version-portrait/
  - DA marron glacé × pistache, fonds beige et crème, rendez-vous et pied de page en marron, boutons verts (sauf « Prendre rendez-vous » de la présentation en marron foncé, « Envoyer ma demande » en sable).
  - Polices : Cormorant Garamond (nom et logo), Familjen Grotesk (titres) et Albert Sans (textes).
  - Vidéo d'accueil qui commence sur les bancs (`assets/videos/amphitheatre-bancs.*`).
  - Le nom glisse du haut de page jusqu'à la présentation ; « Vous êtes … ? » ; boutons « En savoir plus » vers les pages domaines.
  - Copies de sauvegarde : `avant-essai.html`, `avant-palette.html`, `avant-typeset.html`. Page d'essai pour les tests : `essai.html`.
- **Pages domaines** (`domaines/`, générées par `domaines/_generateur.py`) : aux couleurs de la nouvelle version.
  - Contentieux civil : vidéo du livre ouvert.
  - Contentieux commercial : vidéo d'échecs noir et blanc.
  - Conseil juridique : vidéo d'échecs en bois pour l'instant, à remplacer (piste : `propositions site internet/videos-a-garder/reunion-signature-documents.mp4`).
- **Vérifications** : `node outils/verifier.mjs` avant et après chaque modification (règles dans `CLAUDE.md`).

## Refonte du 29 décembre (demandes de Sarah, remplace les décisions plus anciennes ci-dessous)
- Familjen Grotesk pour les titres de page et de section, Albert Sans pour les textes, Cormorant Garamond pour le nom et le logo. Interlignes harmonisés.
- Page principale : trois blocs (Contentieux civil, Contentieux commercial, Conseil), titres seuls, lien vers la page. Section publications retirée ; l'onglet Publications mène à la page « Analyses et décryptages » (`publications/index.html`).
- Pages domaines, même modèle : en-tête brun (beige pour le civil) avec titre et phrase, thèmes au défilement avec image en filigrane, sans gras ; **Contentieux civil seulement** : en-tête beige et texte clair sur l'image assombrie (Sarah refuse cet effet sur les deux autres pages), puis déroulement, rendez-vous, pied de page (section « Autres domaines d'intervention » supprimée à la demande de Sarah : elle coupait le marron).
- Contrefaçon : déplacée dans le Contentieux commercial, en dernier thème. La page Propriété intellectuelle est fusionnée dans Conseil (l'ancienne adresse y renvoie).
- Conseil : textes à relire par Sarah (rédigés à partir de ses idées), ainsi que les quatre étapes « mission de conseil ».
- **À revoir : les en-têtes des pages domaines.** Sur le civil, l'enchaînement beige, marron (livre assombri), marron (rendez-vous) ne convient pas à Sarah. À décider en même temps que l'en-tête de la page Conseil. Ne rien changer avant son accord.
- **Polices** : appliquées à tout le site le 30 décembre (choix de Sarah). Titres en Familjen Grotesk (« un esprit un peu art déco, très subtil », moins « IA »), texte en Albert Sans, nom et logo SM en Cormorant Garamond, inchangés. Essais refusés pour le nom : Albert Sans, capitales espacées, version fine. Page d'avant : `version-portrait/avant-familjen.html`.
- **Nom et logo : police à choisir** (en attente de Sarah). Elle cherche une police qui fasse le pont entre Cormorant et Familjen, ou une DA d'accueil un peu modifiée. Essais : `propositions site internet/da-accueil.html` (Belleza, conseillée ; Hedvig Letters Serif ; Tenor Sans ; Schibsted Grotesk ; image claire ou assombrie). Le logo suivrait la police du nom, et les deux seraient enregistrés en dessin (SVG) : deux polices chargées seulement. Sarah aimerait n'avoir que deux polices, avec une même police pour le nom et les titres (réserve sur le « a » de Belleza). Essai du site entier : `propositions site internet/essai-site.html` (Belleza, Hedvig Letters Serif, Tenor Sans, Fahkwang ; pour le nom et les titres, ou le nom seul).
- **Audit des polices** (30 décembre), corrections proposées, pas encore validées : hébergement des polices et du script de défilement sur le site (WOFF2, licences OFL), contrastes trop faibles, apostrophes courbes et espaces insécables, texte agrandi à 200 % sur les pages domaines.
- Section « Votre situation appelle une stratégie sur mesure. » : version d'origine rétablie partout (marron foncé #2b211c, phrase sur une ligne centrée, « Prendre rendez-vous » dessous ; deux lignes sur téléphone).
- **Trois blocs de l'accueil** : style et couleurs actuels gardés pour l'instant (décision de Sarah, 30 décembre). Elle hésite avec le style « Colonnes et filets, sans image » (option B de `propositions site internet/choisir-police-et-blocs.html`) : à trancher en même temps que la police des titres. Autres couleurs possibles, si elle veut y revenir : `propositions site internet/couleurs-des-trois-blocs.html`.
- **Images figées ou vidéos** : pages de test dans `propositions site internet/images-figees/` (`test-civil`, `test-commercial`, `test-conseil-1` plan large, `test-conseil-2` plan rapproché ; à refaire avec `_generer.py` si les pages changent) et comparaison avec la vidéo sur `propositions site internet/image-ou-video.html`. Rien n'est appliqué, choix de Sarah attendu.
- **« Et bien d'autres situations »** (civil) : détaché de la liste et en italique, sans description ni clic (choix de Sarah pour l'instant, 30 décembre).
- **Thèmes des pages domaines (30 décembre)** : le texte reste toujours au centre, à la même place, face au titre ; un retour à la ligne à chaque nouvelle phrase.
- **Choix attendu** : police des titres, à essayer sur `propositions site internet/choisir-police-et-blocs.html`.
- Copies d'avant : `domaines/avant-refonte-*.html`, `version-portrait/avant-blocs.html`.

## En cours : textes du Contentieux commercial
Décisions de Sarah :
- **A. Vos relations commerciales** (titre élargi, inclut les clients) :
  1. Inexécution, retard ou mauvaise exécution d'un contrat
  2. Rupture brutale de relations commerciales établies
  3. Impayés, en demande comme en défense (recouvrer une créance ou contester une somme réclamée)
  - Mentionner fournisseurs, distributeurs, prestataires et clients (professionnels ou consommateurs) dans le paragraphe d'introduction.
  - « Réclamations de clients » : à confirmer (élément à part ou seulement dans l'introduction).
- **B. La protection de votre activité** : concurrence déloyale et parasitisme ; contrefaçon.
- **C. La vie de votre société** :
  - Conflits entre associés
  - Contentieux post-acquisition : garantie d'actif et de passif, contestation du prix définitif (et autres idées à proposer, par exemple complément de prix / earn-out, non-concurrence du cédant : à valider par Sarah)
  - Responsabilité du dirigeant
  - Retiré : contestation de décisions d'assemblée générale.
- Retirés de cette page (pour le Contentieux civil) : baux commerciaux, vices cachés, responsabilité civile délictuelle.

À décider :
- **Phrase sous le titre** : décidé, on garde « Vous faites face à un différend dans le cadre de vos relations d'affaires. » Les idées « en demande comme en défense » et « entreprises de toute taille » passent dans le paragraphe d'introduction.
- **Tous les textes de la page** : propositions envoyées le 15 décembre, en attente des corrections de Sarah.

## Mise en page des pages domaines (à appliquer avec les nouveaux textes)
- Garder la phrase sous le titre du Contentieux commercial : « Vous faites face à un différend dans le cadre de vos relations d'affaires. »
- Retirer le bouton « Prendre rendez-vous » sous le titre (haut de page) et celui du bloc du bas : le bouton apparaît trop souvent.
- Fin de page trop lourde (marron / beige / marron) : remonter « Autres domaines d'intervention » au-dessus du bloc « Votre situation appelle… », pour enchaîner le bloc marron et le pied de page.
- Remplacer « Défendre votre activité. » et son paragraphe (formulation à revoir) : propositions de textes envoyées le 15 décembre.

## Fait le 15 décembre (Contentieux commercial)
- Structure en encadrés (sans A, B, C) : Responsabilité contractuelle, Rupture brutale de relations commerciales, Recouvrement de créances, Contentieux de la concurrence, Contrefaçon, Conflits entre associés, Contentieux post-acquisition de société, Responsabilité du dirigeant. Textes en mode définition ou cas concret, à relire par Sarah.
- Chapô d'en-tête à la place de la section d'introduction.
- Méthode en 4 étapes en bas de page (Analyse du dossier, Recherche d'une solution amiable, Procédure judiciaire, Exécution des décisions), réutilisable pour le Contentieux civil (`methode_html()` dans le générateur).
- Sur les 3 pages domaines : bouton du haut retiré, « Autres domaines » avant le bloc marron, bloc marron avec un simple lien « Prendre rendez-vous ».

## Fait le 15 décembre (suite)
- Contentieux commercial : phrase d'intro supprimée ; « Recouvrement de créances » corrigé (parfois ; injonction de payer, référé-provision ou action au fond) ; encadré Contrefaçon déplacé vers la page PI.
- Méthode en 4 étapes : « Recherche d'une solution amiable » (lorsque c'est opportun) et « Procédure judiciaire » (mesures conservatoires, action au fond ou en référé) corrigées.
- Nouvelle page **Propriété intellectuelle** (`domaines/propriete-intellectuelle.html`) : parties Conseil et Contentieux, formation de Sarah. Textes provisoires à retravailler. Pas encore de vidéo (haut de page sans image).
- Nouvelle page **Honoraires** (`version-portrait/honoraires.html`) dans le menu : quatre modes (temps passé, forfait, abonnement, honoraire de résultat), mention de la convention écrite, sans taux. Textes provisoires à retravailler ; premier rendez-vous gratuit non décidé.
- Menu : « Honoraires » ajouté ; « Propriété intellectuelle » dans la liste Domaines (page principale et pages domaines) ; numéros retirés du menu déroulant.
- Outil de contrôle amélioré : les vidéos sont cachées au lieu d'être recouvertes (le menu et le texte du haut de page sont maintenant comparés) ; seuil en nombre de pixels (un petit changement n'est plus ignoré). Instabilité identifiée : l'ancienne page d'accueil à la racine (`index.html`, archive, non modifiée depuis longtemps) varie parfois de 3 px en hauteur sur mobile d'une capture à l'autre (2 fois sur une dizaine de passages). Sans conséquence ; à rendre stable si ça gêne.

## Fait le 15 décembre (mise en page du Contentieux commercial)
- Propositions de mise en page : `propositions site internet/pages/mise-en-page-commercial.html` (grille, lignes éditoriales, sommaire, mosaïque, accordéon). Choix de Sarah : **mosaïque** pour le Contentieux commercial ; garder les autres pour varier sur les autres pages.
- Mosaïque appliquée : titres seuls au repos, texte au survol (toujours visible sur mobile, au focus au clavier), mots clés en gras, un encadré marron éclairci (#6e5446), un encadré vert clair de la charte (#b9bca3, pas de vert menthe).
- « Conflits entre associés » et « Responsabilité du dirigeant » fusionnés en un encadré court « Associés et dirigeants » (domaine moins pratiqué pour l'instant).

- Mosaïque du Contentieux commercial (version actuelle) : rangées de deux encadrés de même hauteur et titres de même taille ; le premier de chaque rangée est ouvert à l'arrivée, survoler (ou cliquer, ou Tab) l'autre l'élargit et rétracte le premier ; encadrés en verre dépoli sur l'image de la vidéo d'échecs ; tout empilé et ouvert sur mobile.

- Mise à jour : un seul encadré ouvert à la fois sur toute la mosaïque (Responsabilité contractuelle à l'arrivée), rangées fermées en deux encadrés égaux, fond d'échecs retiré, encadrés un peu moins hauts (300 px). Sur les pages domaines, la barre du menu reste transparente au défilement (seuls la pastille et les boutons flottent).

## Idée de publication
- « Contester une marque, ou défendre la vôtre » : les voies d'action (observations, opposition, preuve d'usage, nullité, déchéance, INPI ou tribunal), avec délais et articles du Code de la propriété intellectuelle. Inspiré d'un article de confrère : à réécrire entièrement avec les mots de Sarah, et vérifier chaque référence (articles et décisions) avant publication.

## Plan d'action (établi le 26 décembre, à compléter par Sarah)

### Étape 1 · Les textes des pages
1. ~~Contentieux civil~~ : fait le 26 décembre, en lignes éditoriales (Responsabilité civile, Vices cachés et malfaçons, Assurances, Cautionnement ; Consommation retirée), mention « Et bien d'autres situations », méthode en 4 étapes. Baux retirés pour l'instant. Phrase sous le titre gardée. À relire par Sarah.
   - 29 décembre : phrase de fin raccourcie (« Et bien d'autres situations. »). Cinq animations proposées pour annoncer les catégories : `propositions site internet/pages/animations-civil.html` (filets, grand index, titre qui reste, livre, surligneur). Choix de Sarah : **le titre qui reste**, avec les autres catégories visibles en plus clair avant et après (appliqué à la page ; copie d'avant : `propositions site internet/pages/contentieux-civil-avant-titres-fixes.html`). Le **surligneur** est gardé pour plus tard, peut-être pour les Analyses et décryptages.
   - « Et bien d'autres situations » est devenue la cinquième entrée de la liste, un peu plus petite et cliquable, avec une énumération (prêt entre particuliers, contrat mal exécuté, annulation d'une vente, somme versée à tort, trouble anormal de voisinage, etc.) à valider par Sarah.
   - **À retravailler** : Sarah trouve la version civile trop classique et simple, et préfère cette mise en page à la mosaïque du commercial (jugée trop grossière). Essai sur le commercial avec cinq effets à activer un par un : `propositions site internet/pages/commercial-titres-fixes.html`. Choix des effets attendu, à appliquer ensuite aux deux pages (varier un détail entre elles).
   - Contentieux civil **et** commercial : même mise en page (titres qui suivent la lecture, filet de lecture, texte centré face au titre, une seule police dans les descriptions ; fond qui change sur le commercial seulement). Ancienne mosaïque : `propositions site internet/pages/contentieux-commercial-mosaique.html`.
   - Trois propositions de relief à comparer : `propositions site internet/pages/relief/1.html` (dossiers à onglets), `2.html` (deux pans), `3.html` (feuillets sur l'image), avec choix de la police des titres. Choix de Sarah attendu.
   - **Demande** : donner du relief (Sarah trouve la page trop lisse, la police des titres trop « roman » partout, les tailles à revoir). Diagnostic « indices d'IA » donné le 29 décembre, avec 5 questions à Sarah : pourquoi les clients la choisissent, ce qu'elle fait différemment, les dossiers voulus, l'apport de Montréal, son univers réel (photos).
   - À corriger sur la page principale : la liste du Contentieux civil annonce encore les baux et la consommation, retirés de la page dédiée.
2. Conseil juridique : sections Rédaction contractuelle, Propriété intellectuelle (renvoi vers la page PI), Support juridique des entreprises (idées notées dans le README : pré-contentieux, service juridique externalisé, recouvrement externalisé…).
3. Propriété intellectuelle : textes définitifs des parties Conseil et Contentieux.
4. Honoraires : textes définitifs ; décider du premier rendez-vous gratuit.
5. Page principale : section Domaines à mettre à jour (4 domaines avec la PI), place de « Éclairer vos décisions, puis défendre vos choix ».

### Étape 2 · La mise en page et les visuels
6. Une mise en page différente par page domaine (pistes : lignes éditoriales, sommaire, mosaïque déjà prise par le commercial).
7. Vidéos : Conseil juridique (piste : réunion avec signature), Propriété intellectuelle (à trouver).
8. Icônes ou illustrations des domaines (prompt Claude Design à préparer).

### Étape 3 · Les publications
9. ~~Modèle de page d'article~~ : fait le 26 décembre (`publications/`, généré par `domaines/_generateur.py`, source de chaque article dans `publications/_sources/`) : étiquettes, sommaire, encadré « Points d'attention », appel au rendez-vous, avertissement, textes de référence repliables. Page de liste `publications/index.html`.
   - (Mis de côté le 29 décembre : corrections de Sarah à venir.) Étiquette de cet article : « Guide du dirigeant » (choix de Sarah, 29 décembre). Premier article publié : « Créance impayée entre commerçants : comment agir ? » (texte de Sarah), en tête de la section Publications de la page principale.
10. Premiers articles (idée : « Contester une marque, ou défendre la vôtre »).

### Étape 4 · Ce qui doit fonctionner avant l'ouverture
11. Menu sur mobile : aujourd'hui, sous 900 px de large, il ne reste que le bouton « Rendez-vous ».
12. Formulaire de contact : le relier à un vrai envoi (ou à Cal.com) et retirer le faux message « envoyé ».
13. Mentions légales et politique de confidentialité (obligatoires, surtout avec un formulaire).
14. Accessibilité (audit impeccable) : contrastes trop faibles, bouton pause pour la vidéo et le mot qui change.
15. Vidéos qui disparaissent dans Firefox : adresses fixes (jsDelivr).
16. Vérification complète sur mobile et légèreté des pages (taille des vidéos et de la photo).

### Étape 5 · La mise en ligne
17. Nom de domaine (ex. sarahmostfa-avocat.fr) branché sur GitHub Pages.
18. Faire de `version-portrait/` la page d'accueil réelle du site (aujourd'hui, la racine affiche encore l'ancienne version).
19. Ranger ce qui ne doit pas être public : maquettes, propositions, essais, page de diagnostic (le dépôt et le site sont publics).
20. Référencement : titre et description par page, sitemap, données « cabinet d'avocat », Google Search Console.
21. Côté Sarah : fiche Google Business Profile, inscriptions aux annuaires (Barreau de Lyon, CNB).

### Idées en réserve
- Prise de rendez-vous en ligne avec Cal.com (maquette prête).
- Page ou section « Moyens d'action » (en partie couverte par la méthode en 4 étapes).
- SM = « Sur Mesure ».
- Couvertures colorées façon nuancier pour la page PI.
- FAQ par page domaine.
- Logo et skyline de Lyon (en attente).

## À régler plus tard
- Vidéos qui disparaissent par moments dans Firefox sur le Mac de Sarah (voir README, « Idées en attente »).
