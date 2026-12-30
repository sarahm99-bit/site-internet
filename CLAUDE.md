# Site de Sarah Mostfa : règles de travail

- La version de référence à faire évoluer est `version-portrait/`. Les anciennes versions et les choix tranchés sont dans `archives/` ; `propositions site internet/` ne garde que ce qui attend une décision de Sarah.
- `PRODUCT.md` décrit le cabinet, les clients et ce qu'il ne faut jamais inventer.

## Vérification obligatoire à chaque modification

1. **Avant de modifier**, lancer `node outils/verifier.mjs`. Il doit afficher « 0 problème(s), 0 capture(s) différente(s) ». Sinon, signaler l'écart à l'utilisatrice avant de toucher à quoi que ce soit.
2. **Après la modification**, relancer `node outils/verifier.mjs` :
   - tout « problème » (erreur JavaScript, fichier ou lien cassé, image absente, débordement) est à corriger ;
   - chaque capture différente indique les zones qui ont bougé. Ouvrir les captures de `outils/resultats/` : seules les zones volontairement modifiées doivent avoir changé, en ordinateur comme en mobile. Toute autre différence est une régression à corriger avant de continuer.
3. **Regarder le rendu** des zones modifiées, en ordinateur et en mobile, avec les vraies polices quand c'est possible.
4. Une fois le résultat validé, mettre à jour les références avec `node outils/verifier.mjs --reference` et les committer avec la modification.
5. **Après le push**, attendre que le déploiement GitHub Pages du commit soit « completed success » avant de donner un lien. En cas d'échec, lire le journal et relancer.
6. Dire à l'utilisatrice ce qui a été vérifié et ce qui ne l'a pas été (par exemple ce que l'environnement ne peut pas charger).

Pour un changement important, garder une copie de la page d'avant dans `archives/version-portrait/` (comme `avant-typeset.html`).

Installation de l'outil dans un nouvel environnement : `cd outils && npm install`. Playwright est déjà installé globalement.

## Cohérence et respect des demandes

- **Ne rien inventer** : ne modifier que ce que Sarah a demandé. Toute autre idée se propose, elle ne s'applique pas sans son accord.
- **Toujours chercher la cohérence** : un élément commun à plusieurs pages (section rendez-vous, pied de page, boutons, menu) garde partout la même couleur et la même forme.
- **Couleurs** : réutiliser celles du site. « Marron » pour un fond de section désigne le marron foncé `--noir` (#2b211c), celui du pied de page et de la section rendez-vous de l'accueil, pas `--brun` (#4a3329), réservé aux petits détails.
- **Polices** (choix de Sarah, 30 décembre) : deux polices seulement, Fahkwang pour son nom, le logo SM (graisse 400) et tous les titres de page et de section (graisse 500) ; Albert Sans pour tout le reste. Aucune autre police. Ne pas changer de police, de taille, de graisse ni d'interligne sans l'accord de Sarah ; un même type de texte garde la même police partout.
- **Pas d'affirmation sans contrôle** : vérifier dans le code ou à l'écran avant de dire qu'une chose est faite, et ne jamais inventer un texte, un fait ou une référence juridique.
- « Remets » ou « reprends » : retrouver la version exacte dans l'historique ou les copies `avant-*`, sans l'approcher de mémoire.
- Exceptions décidées par Sarah : en-tête beige et image assombrie sur le Contentieux civil uniquement.
