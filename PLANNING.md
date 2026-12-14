# Planning — Jeux

Format : règle `methode.md`.
Rappel : jamais de fichiers du jeu original ni de code décompilé dans le dépôt (liste blanche `.gitignore`).

## Vlad Tepes Dracula — moteur libre (Python + pygame)
Objectif : rejouer la partie complète à partir du CD original du joueur.

Acquis (voir `Vlad Tepes Dracula/moteur/README.md`) : extraction des données, prototype, lissage et
pack HD, sièges, partie complète (conseil), nouvelle partie / sauvegarde / plein écran, rendu,
mini-carte, curseurs (15/11/2026) — `96352f8`.

- [~] Test des fonctions par Claude (09/12/2026) : essais scriptés (événements simulés, captures) OK ;
  4 bugs corrigés (touche M qui plantait, texte du conseil pendant la mission, assaillants plantés devant
  un archer sur une tour, unités posées dans un recoin fermé) + messages xBR à la fermeture.
  Essai à l'écran avec la vraie souris (13/12) OK : mission gagnée, double-clic, molette, M, B, F11, F5/F9.
  Reste : comparaison avec le jeu original. — `fbea321`
- [ ] Créer `JOURNAL.md` (règles et décisions du projet, skill `journal`)
- [ ] Prochain chantier à définir avec Taaroa (via `/developpement:demarche`)

## Revue
- Fin de chaque chantier : `developpement:revue-code`.
