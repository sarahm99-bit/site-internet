# Où on en est (dernière mise à jour : 15 décembre 2026)

## État du site
- **Version principale** : `version-portrait/index.html`, en ligne sur https://sarahm99-bit.github.io/site-internet/version-portrait/
  - DA marron glacé × pistache, fonds beige et crème, rendez-vous et pied de page en marron, boutons verts (sauf « Prendre rendez-vous » de la présentation en marron foncé, « Envoyer ma demande » en sable).
  - Polices : Cormorant Garamond (nom, titres) et Albert Sans (textes).
  - Vidéo d'accueil qui commence sur les bancs (`assets/videos/amphitheatre-bancs.*`).
  - Le nom glisse du haut de page jusqu'à la présentation ; « Vous êtes … ? » ; boutons « En savoir plus » vers les pages domaines.
  - Copies de sauvegarde : `avant-essai.html`, `avant-palette.html`, `avant-typeset.html`. Page d'essai pour les tests : `essai.html`.
- **Pages domaines** (`domaines/`, générées par `domaines/_generateur.py`) : aux couleurs de la nouvelle version.
  - Contentieux civil : vidéo du livre ouvert.
  - Contentieux commercial : vidéo d'échecs noir et blanc.
  - Conseil juridique : vidéo d'échecs en bois pour l'instant, à remplacer (piste : `propositions site internet/videos-a-garder/reunion-signature-documents.mp4`).
- **Vérifications** : `node outils/verifier.mjs` avant et après chaque modification (règles dans `CLAUDE.md`).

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

## Prochaines étapes
1. Valider la phrase sous le titre et la liste finale du Contentieux commercial.
2. Rédiger un court texte par thème (situation, ce qu'on peut faire, exemple) → corrections de Sarah.
3. Section « Comment ça se passe » (étapes : analyse, courrier et négociation, procédure, jugement, exécution ; vérifier la mention du tribunal des activités économiques de Lyon).
4. Même travail pour Contentieux civil, puis Conseil juridique (découpé en sections : Rédaction contractuelle, Propriété intellectuelle avec la formation, Support juridique des entreprises avec les idées notées dans le README).
5. Mise en page différente pour chaque page domaine (garder le haut de page actuel).
6. Ensuite : page Honoraires (dans le menu), référencement, rubrique articles.

## À régler plus tard
- Vidéos qui disparaissent par moments dans Firefox sur le Mac de Sarah (voir README, « Idées en attente »).
