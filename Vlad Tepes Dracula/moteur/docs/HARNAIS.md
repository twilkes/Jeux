# Harnais et dépendances — moteur

> Généré par `doc-harnais.py` le 06/12/2026 : ne pas modifier à la main, relancer le script.

## Harnais Claude

### Instructions chargées à chaque session

| Fichier | Rôle |
|---|---|
| `H:\workspace\CLAUDE.md` | instructions du dossier |
| `H:\workspace\.Claude\workspace.md` | importé (@) : Espace de travail de Taaroa (H:\workspace) |
| `H:\workspace\.claude\rules\general.md` | règle : Règles générales (tous les projets de H:\workspace) |
| `H:\workspace\.claude\rules\git.md` | règle : Règles git / GitHub (tous les projets) |
| `H:\workspace\.claude\rules\methode.md` | règle : Méthode de travail (tous les projets) — Taaroa, 06/12/2026 |
| `H:\workspace\.claude\rules\projets.md` | règle : Index des projets, par domaine |
| `H:\workspace\Developpement\CLAUDE.md` | instructions du dossier |
| `H:\workspace\.Claude\developpement\regles.md` | importé (@) : Domaine Développement (H:\workspace\Developpement) |

### Suivi du projet

`README.md`

### Réglages partagés (`.claude/settings.json`)

Plugins activés : `developpement@workspace`.

### Skills et agents disponibles

| Niveau | Type | Nom | Quand |
|---|---|---|---|
| commun | skill | `journal` | Tenir le JOURNAL.md d'un projet de H:\workspace — ajouter une règle (Rnn), une décision (Dnn), une question ou une contradiction, avec date et source. À utiliser dès que Taaroa énonce une règle, tranche un choix, ou qu'une nouvelle règle en contredit une ancienne. |
| commun | agent | `gardien-depot` | Vérifie que rien de sensible ou de protégé n'est indexé dans un dépôt de H:\workspace. À lancer avant chaque commit ou push. |
| commun | agent | `revue-harnais` | Revue d'optimisation du harnais Claude (règles, mémoire, skills, agents) d'un projet ou de .Claude : moins de tokens, même précision. À lancer après un chantier qui touche la configuration, ou si les sessions semblent lourdes. |
| domaine (developpement) | skill | `developpement:carte-code` | Génère ou met à jour docs/CARTE-CODE.md, la carte du code source (modules, rôles, classes et fonctions avec leur ligne, qui importe qui), puis s'en sert pour s'orienter. Avant d'explorer un code inconnu, après un changement de structure, ou /developpement:carte-code. |
| domaine (developpement) | skill | `developpement:demarche` | Conduit une fonctionnalité ou un changement important de bout en bout avec les agents du plugin developpement, jusqu'à la livraison. Pour toute nouvelle fonctionnalité ou changement multi-fichiers ; pas pour une petite correction. |
| domaine (developpement) | skill | `developpement:doc-harnais` | Génère docs/HARNAIS.md - harnais Claude du projet (instructions, règles, plugins, skills et agents disponibles) et dépendances (déclarées, versions installées, importées par le code). Après un changement de configuration Claude ou de dépendances, ou /developpement:doc-harnais. |
| domaine (developpement) | skill | `developpement:doc-md` | Conventions pour écrire ou réviser une documentation .md d'un projet, lisible à la fois par un LLM (lecture partielle, peu de tokens) et par un développeur. Pour tout README, ARCHITECTURE ou fichier de docs/, ou /developpement:doc-md. |
| domaine (developpement) | agent | `developpement:analyste` | Étape 1 (besoin) d'un projet de développement. Transforme une demande de Taaroa en règles métier explicites, cas limites et questions ouvertes, en les confrontant au JOURNAL.md existant. À lancer avant de concevoir une fonctionnalité nouvelle ou ambiguë. |
| domaine (developpement) | agent | `developpement:architecte` | Étape 2 (conception) d'un projet de développement. À partir de règles métier validées, produit un plan technique - modules et fichiers touchés, structures de données, étapes, risques et tests à écrire. À lancer avant de coder un changement important. |
| domaine (developpement) | agent | `developpement:critique` | Critique un plan de conception avant le code : oublis, règles du JOURNAL.md, cas limites, régressions, solution plus simple. Pas pour du code déjà écrit (relecteur). |
| domaine (developpement) | agent | `developpement:debogueur` | Enquête sur un bug ou un résultat anormal : reproduit, prouve la cause, propose un correctif minimal. À lancer dès qu'un test échoue de façon incomprise. |
| domaine (developpement) | agent | `developpement:documentaliste` | Met la documentation d'un projet de développement en accord avec le code - régénère la carte du code et le harnais, met à jour README, ARCHITECTURE et docs/ selon les conventions doc-md, vérifie les liens. En fin de chantier (étape 9 de demarche) ou quand la doc semble périmée. |
| domaine (developpement) | agent | `developpement:redacteur-tests` | Écrit les tests automatiques à partir des règles du JOURNAL.md et du plan, selon les conventions du projet. À lancer quand une règle est validée ou une fonctionnalité planifiée. |
| domaine (developpement) | agent | `developpement:relecteur` | Étape 5 (relecture) d'un projet de développement. Relit le changement en cours pour trouver des défauts - erreurs de logique, règles métier du JOURNAL.md non respectées, sécurité, données sensibles. À lancer avant de proposer un commit. |
| domaine (developpement) | agent | `developpement:revue-code` | Revue de cap : le code d'un chantier (ou depuis un commit) sert-il toujours l'objectif du PLANNING.md, le JOURNAL.md et l'architecture ? À lancer en fin de chantier ; pour les bugs d'un diff, utiliser relecteur. |
| domaine (developpement) | agent | `developpement:testeur` | Étape 4 (tests) d'un projet de développement. Lance les tests existants, rapporte les résultats réels, et identifie les cas non couverts par le changement en cours. À lancer après avoir codé. |

### Scripts de la configuration

- `H:\workspace\.Claude\developpement\scripts\carte-code.py`
- `H:\workspace\.Claude\developpement\scripts\doc-harnais.py`
- `H:\workspace\.Claude\developpement\scripts\verifier-doc.py`
- `H:\workspace\.Claude\scripts\installer.ps1`
- `H:\workspace\.Claude\scripts\mesure-harnais.ps1`

## Dépendances

Environnement : aucun `.venv`, `node_modules` ni `Cargo.lock` : versions installées non lues.

Aucune dépendance déclarée (pas de pyproject, requirements ni package.json).

### Importées par le code

Nom d'import (en Python souvent différent du paquet : `cv2` = opencv-python) et nombre de fichiers.

`PIL` (4), `numpy` (3), `pygame` (4)
