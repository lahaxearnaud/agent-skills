# ADR-0030 : Revue statique Docker et Compose

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Contexte

Les risques de build, de distribution d'image et d'exécution de conteneur traversent plusieurs fichiers et environnements. Des règles isolées (USER, latest, privileged) ne suffisent pas à établir une vulnérabilité ou la configuration effective. Les recommandations de performance et d'exploitation sont également utiles.

## Décision

Publier une seule skill `docker-static-review` dans security, couvrant Dockerfile/Containerfile, BuildKit, Compose, CI et images, avec spécialisation PHP/Symfony, Vue/JS, Flutter et services de données. Reconstituer la cible de build et la configuration effective par environnement, séparer sécurité, risque conditionnel et amélioration technique, et conserver les cas et sources attribués hors ligne. Appliquer [ADR-0028](0028-review-detection-playbooks.md) et [ADR-0029](0029-prefer-executable-search-commands.md). Limiter l'exécution à la lecture/recherche statique : ni build, pull, daemon, résolution Compose distante ni commandes du projet. Les scanners sont des aides documentées et leurs rapports fournis des indices, pas des preuves.

## Conséquences

Une même revue peut relier artefacts, privilèges et déploiement, sans duplication de la revue supply chain ([ADR-0027](0027-static-supply-chain-review.md)). L'absence de données d'infrastructure, de versions ou d'overrides doit être explicite. Les avis et recommandations évoluent : maintenir le corpus et les scénarios. Kubernetes et l'audit hôte dynamique restent hors périmètre.
