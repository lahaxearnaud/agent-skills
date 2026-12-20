# ADR-0027: Revue statique de la chaîne d’approvisionnement logicielle

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Le [ticket #8](https://github.com/lahaxearnaud/agent-skills/issues/8) demande une analyse des dépendances, de la construction, de la CI et de la distribution en PHP/Symfony, JS/Vue et Flutter/Dart natif/Web. Un SCA/SBOM identifie des composants mais ne démontre ni l'origine effectivement sélectionnée, ni l'exécution, ni le franchissement de privilèges, ni les garanties du binaire publié.

## Decision

Ajouter `supply-chain-static-review`, source-only et autonome. Tracer identité, résolution, provenance, contrôles, exécution et privilèges jusqu'à l'artefact consommé. Séparer défaut établi, candidat incomplet et hypothèse non établie; exiger preuves fichier:ligne, conditions et limites. Ne pas présumer registre public, permissions ou compromission. Analyser les réglages effectifs et versions, notamment restrictions CI récentes. Corpus distinct, notes hors ligne attribuées; aucun téléchargement de paquet suspect, installation, exécution, probe, validation de secret ou publication du projet audité.

## Consequences

Couverture des graphes de dépendances, hooks et outils, flux CI/cache/artefact, attestations et livraison. Les locks, pins et signatures n'établissent pas seuls une provenance sûre. Distinction avec RCE applicative, fuite de données et SCA. Les scénarios synthétiques n'établissent ni exploitation ni performance générale. Complète [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0003](0003-static-security-review-scope.md), [ADR-0009](0009-offline-skill-references.md), [ADR-0011](0011-conditional-primary-source-consultation.md).
