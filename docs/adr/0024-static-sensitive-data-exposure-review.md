# ADR-0024: Revue statique des divulgations involontaires de données sensibles

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Le [ticket #5](https://github.com/lahaxearnaud/agent-skills/issues/5) demande de tracer les données sensibles vers les destinataires non prévus au-delà d'une route, sur PHP/Symfony, Vue/JS et Flutter/Dart natif et Web. Une autorisation correcte n'empêche pas l'exposition d'un secret dans un DTO, un export, une trace d'observabilité, un cache partagé ou un bundle. Inversement, une propriété publique, une valeur factice ou un log expurgé ne constitue pas une fuite.

## Decision

Ajouter `sensitive-data-exposure-static-review`, autonome et source-only, avec preuve de classification, destinataire prévu, représentation réellement transmise, flux inter-fichiers, destinataire effectif et contrôle en vigueur. Qualifier séparément la divulgation établie statiquement, le candidat incomplet et l'absence de preuve pour un chemin. Ne jamais afficher de secret réel, tester une clé, faire une requête métier, lancer un navigateur/scanner ou exécuter le code cible. Les références hors ligne résument des sources attribuées; le corpus indépendant sépare les cas consultés, pistes et cas voisins des scénarios synthétiques.

## Consequences

La revue suit sérialisation, erreurs, logs, SDK et traces, URI/en-têtes/redirections, artefacts distribués, notifications et exports, ainsi que l'isolation des caches. La confidentialité d'une représentation dépend du destinataire, de la durée et des permissions, pas seulement de l'encodage, d'un nom de champ ou du chiffrement de transport. Les interfaces de bibliothèque sont qualifiées avec conditions d'intégration; aucune exploitation observée n'est déduite d'un avis ou code statique. Les violations d'une politique d'accès objet/propriété restent du ressort de l'autorisation; le stockage mobile local et les primitives crypto restent traités séparément. La couverture des mécanismes et l'évaluation qualitative ne garantissent pas la détection sur un dépôt réel.

Complète [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0003](0003-static-security-review-scope.md), [ADR-0009](0009-offline-skill-references.md), [ADR-0011](0011-conditional-primary-source-consultation.md), [ADR-0016](0016-static-authorization-review.md) et [ADR-0022](0022-static-cryptography-review.md).
