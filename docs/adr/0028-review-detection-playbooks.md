# ADR-0028: Guides opérationnels de détection pour les revues de sécurité

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Les 14 skills `*-review` disposent de méthodes et de références hétérogènes. Une revue rapide a besoin de critères de recherche concrets ; une revue approfondie doit continuer au-delà des correspondances lexicales et qualifier précisément les flux et les contrôles. Les corpus existants contiennent des niveaux de preuve différents.

## Decision

Proposer pour chaque skill une référence locale `references/detection-playbook.md` : recherche textuelle par mécanisme, contraste synthétique entre chemin suspect et contrôle, questions de traçage, conditions et limites. Le point d'entrée de la skill rend la recherche rapide puis la qualification approfondie explicites. Un index local `references/case-discovery-index.md` rattache les cas documentés aux recettes et signale les notes incomplètes ; il reste consultable à la demande plutôt que chargé systématiquement. Maintenir les exemples comme données de revue statique, sans exécution du projet ni des charges. Ne pas modifier le périmètre ni le vocabulaire de preuve de chaque skill.

## Consequences

- Les recettes restent utilisables hors ligne, indépendamment du corpus de maintenance (voir [ADR-0009](0009-offline-skill-references.md) et [ADR-0011](0011-conditional-primary-source-consultation.md)).
- Une correspondance textuelle n'est pas une vulnérabilité. Les contrôles, chemins alternatifs et inconnues doivent être documentés avant conclusion.
- La duplication partielle des résumés facilite la consultation mais impose de maintenir l'index avec les cas sources. Les pistes non qualifiées restent telles quelles.
- Comparer les résultats d'une prochaine modification sur des scénarios statiques ; la réussite de recherches textuelles ne mesure pas le rappel ou la précision sur des applications réelles.
