# ADR-0023: Revue statique de l’épuisement des ressources

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Les applications PHP/Symfony, Vue/JS et Flutter/Dart peuvent amplifier un coût à partir de données contrôlables, notamment avant la validation, dans les calculs, requêtes, traitements asynchrones, caches et services facturés. Un plafond par requête n'établit pas à lui seul un budget des ressources réellement sollicitées. Le [ticket #4](https://github.com/lahaxearnaud/agent-skills/issues/4) demande une revue source-only distincte des problèmes de performance usuels et des DDoS réseau volumétriques.

## Decision

Ajouter `resource-exhaustion-static-review` comme skill autonome couvrant les ressources CPU, mémoire, disque, connexions, workers, DB, cache/queue, quotas et coûts externes. Traiter les flux du contrôleur au service, aux producteurs et consommateurs, y compris les réponses de services et l'impact local des clients Flutter/Vue. Tracer l'acteur, la dimension et son unité, les transformations, le coût/cycle de vie effectif, les limites et leur ordre/périmètre, la ressource et les conclusions proportionnées. Distinguer une amplification ou accumulation établie statiquement, un candidat incomplet et une faiblesse non établie pour ce chemin. Ne pas exécuter le code cible ou des charges, mesurer la saturation, scanner ou stresser un service dans cette revue.

Le package contient des références attribuées utilisables hors ligne; le corpus indépendant qualifie les avis consultés, leurs limites et les pistes, sans les confondre avec l'évaluation par scénarios. La couverture 40–60 cas du ticket reste indicative et ne justifie pas l'invention de faits.

## Consequences

Les contrôles doivent porter sur la vraie unité (octets décompressés, profondeur et largeur, cardinalité, durée, fan-out, tentatives, coût et concurrence), avant le coût et dans les chemins d'erreur, alternatifs et asynchrones. Une limite par page, un timeout sans cancellation, une file de messages, une protection client ou un rate limiter après le boot ne démontrent pas un budget global. Les données de déploiement, tarifs et seuils inconnus restent explicites. La revue ne remplace ni les analyses de téléversement, SSRF, autorisation, crypto, ni la mitigation volumétrique d'infrastructure; un impact côté client n'est pas assimilé à une panne serveur. Les recommandations ne prétendent pas démontrer une exploitation. Le corpus, les références et l'évaluation restent maintenables séparément.

Complète [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0003](0003-static-security-review-scope.md), [ADR-0009](0009-offline-skill-references.md), [ADR-0011](0011-conditional-primary-source-consultation.md) et [ADR-0019](0019-static-file-upload-review.md).
