# ADR-0031 : Revue statique des frontières de messages HTTP

- **Status:** Proposed
- **Date:** 2026-12-23
- **Decision owners:** Repository maintainers

## Contexte

Les avis Apache Traffic Server de décembre 2026 illustrent deux mécanismes distincts de désaccord de framing. Les rapports mainteneurs sur les transitions de protocole et le cycle de vie des connexions confirment qu'une revue centrée sur une seule application, la validation d'URL ou l'autorisation ne suffit pas. Le dépôt ne contient pas de méthode dédiée à la cohérence des frontières de messages entre parseurs et états.

## Décision

Proposer `http-request-smuggling-static-review` sous security, avec corpus dédupliqué et références autonomes hors ligne. Examiner HTTP/1.x, les conversions de protocoles, la génération d'en-têtes et de corps, les chemins de réponse anticipée, la réutilisation et les transitions de connexion. Exiger une preuve source/configuration par hop et distinguer primitive, chemin applicatif et impact conditionnel. Les conséquences d'autorisation, SSRF, cache ou disponibilité ne sont pas assimilées à un désaccord de framing sans preuve. Appliquer [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0009](0009-offline-skill-references.md), [ADR-0028](0028-review-detection-playbooks.md) et [ADR-0029](0029-prefer-executable-search-commands.md). Limiter l'évaluation à la revue statique : aucune requête, charge, scanner, exécution de cible ou reproduction de désynchronisation.

## Conséquences

La skill complète les revues SSRF et autorisation ([ADR-0018](0018-static-ssrf-review.md), [ADR-0016](0016-static-authorization-review.md)) sans modifier leurs périmètres. L'interconnexion et les versions effectives restent souvent inconnues; l'agent doit préserver cette incertitude et ne jamais inférer un exploit à partir d'un CVE ou d'une correspondance textuelle. Le corpus initial reste extensible, sans quota artificiel.
