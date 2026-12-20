# Audit transversal des skills de revue de sécurité — 2026-12-20

## Périmètre et méthode

Lecture des 14 `SKILL.md`, des références de leurs packages, des corpus structurés ou fiches de cas existantes. Revue des catalogues de sources/puits, présence de commandes reproductibles, exemples contrastés, garde-fous et capacité de suivre plusieurs fichiers. Aucun nouveau téléchargement d'avis, aucun changement de statut de preuve, aucun code cible exécuté. Les améliorations utilisent les notes existantes et des exemples synthétiques. Les deux passes sont complémentaires : inventaire des signaux puis validation méthodique.

| Skill | Lacune ou amélioration ciblée | Recettes | Enregistrements mappés |
| --- | --- | ---: | ---: |
| [authorization-static-review](../../skills/security/authorization-static-review/references/detection-playbook.md) | Les listes d'opérations et contrôles avaient peu d'exemples concrets ; requêtes tenant, relations, méthodes alternatives et bulk. | 6 | 75 |
| [cryptography-static-review](../../skills/security/cryptography-static-review/references/detection-playbook.md) | Inventaire déjà riche ; concrétiser enveloppes, nonce, retour de vérification, KDF et oracle. | 6 | 47 |
| [file-upload-static-review](../../skills/security/file-upload-static-review/references/detection-playbook.md) | Références courtes ; dissocier validation, noms, stockage, livraison, archives et routes alternatives. | 5 | 34 |
| [mobile-storage-static-review](../../skills/security/mobile-storage-static-review/references/detection-playbook.md) | Documentation par plateforme riche ; recherches exploitables et copie/migration/namespace à suivre. | 8 | 33 |
| [open-redirect-static-review](../../skills/security/open-redirect-static-review/references/detection-playbook.md) | Recherche globale déjà présente ; la segmenter par destination, parser, origines et flux OAuth. | 5 | 60 |
| [path-traversal-static-review](../../skills/security/path-traversal-static-review/references/detection-playbook.md) | Catalogue et méthode existants ; commandes par effet, confinement par composant, extraction et template. | 5 | 50 |
| [prototype-pollution-static-review](../../skills/security/prototype-pollution-static-review/references/detection-playbook.md) | Sémantique détaillée ; commandes par primitive et distinction avec consommateur/héritage. | 6 | 55 |
| [rce-static-review](../../skills/security/rce-static-review/references/detection-playbook.md) | Familles déjà définies ; exemples et requêtes ciblées pour chaque interpréteur, chaînes différées. | 5 | 55 |
| [resource-exhaustion-static-review](../../skills/security/resource-exhaustion-static-review/references/detection-playbook.md) | Inventaire et budgets existants ; recherches par amplification, boucle, DB, files et quotas. | 6 | 49 |
| [sensitive-data-exposure-static-review](../../skills/security/sensitive-data-exposure-static-review/references/detection-playbook.md) | Cartographie de flux existante ; recherches par canal, réception, cache, build, SDK et erreurs. | 8 | 53 |
| [sql-injection-static-review](../../skills/security/sql-injection-static-review/references/detection-playbook.md) | Recherche globale existante ; séparer valeurs, grammaire, listes, second ordre et pilote. | 5 | 61 |
| [ssrf-static-review](../../skills/security/ssrf-static-review/references/detection-playbook.md) | Références compactes ; séparer URL, parser, connexions, redirections, fetch indirect et credentials. | 5 | 24 |
| [supply-chain-static-review](../../skills/security/supply-chain-static-review/references/detection-playbook.md) | Inventaire des fichiers existant ; commandes par identité, contrôle de lock, hooks, CI et artefacts. | 8 | 54 |
| [xss-static-review](../../skills/security/xss-static-review/references/detection-playbook.md) | Recherche globale et exemples déjà présents ; séparer les contextes, double parsing, réponses et bundles. | 7 | 57 |

Total : 85 recettes, 707 enregistrements (non dédupliqués par incident). Les registres XSS non qualifiés (157 + 39 + 95 résultats de recherche, avec recoupements possibles), les listes de pistes et supports de laboratoire ne sont pas promus en cas confirmés. Les cas avec mécanismes manquants ou contestés restent des pistes. Aucun nouveau corpus de CVE n'est ajouté. Les anciens cas continuent à être maintenus dans leurs fichiers d'origine.

## Validation

- Exécution avec `rg` des 85 commandes telles qu'écrites dans les guides, sur leurs fragments synthétiques respectifs : toutes ont identifié le fichier attendu. Ceci vérifie la syntaxe shell/regex et la découvrabilité minimale des exemples, **pas** la précision, ni le rappel sur des dépôts réels. Les contrôles peuvent eux aussi correspondre aux regex par conception.
- Cas transverses : voir [scénarios](review-discovery-scenarios.md). Résultats et limites : [évaluation comparative](review-discovery-evaluation.md).
- Pas de changement de nom ou frontmatter; aucune installation de dépendance cible, aucun scanner actif.

- Script de contrôle rejouable : `python3 maintenance/security/check-review-discovery.py` ([source](check-review-discovery.py)). Résultat sur le snapshot local : 85/85 fragments suspects et 39/85 fragments de contrôle correspondent également ; c'est attendu pour une recherche de pistes, pas un taux de faux positifs de la revue. 420 liens relatifs et les 14 frontmatters vérifiés sans erreur.

- Tentative de découverte dans le snapshot local des 14 skills : `npm_config_offline=true npx --yes skills add . --list` → `ENOTCACHED` (paquet CLI absent du cache, registre indisponible hors ligne). Découverte/installation via CLI non vérifiées.
