# ADR-0025: Revue statique de la prototype pollution JavaScript

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Le [ticket #6](https://github.com/lahaxearnaud/agent-skills/issues/6) vise les applications et bibliothèques JS/TS côté Node, navigateur, Vue et interop JS de Flutter Web. Une API de manipulation d'objets peut exposer une primitive indépendamment d'un endpoint. Une propriété propre, une modification locale ou un gadget lisant une propriété héritée ne démontre pas à elle seule une mutation globale ni un impact RCE/XSS.

## Decision

Ajouter `prototype-pollution-static-review`, autonome et source-only. Tracer clés, segments, valeurs, transformations, opération effective sur l'objet, identité et portée du prototype, puis consommateurs. Séparer verdict sur la primitive/intégrité et verdict sur l'effet de sécurité (établi statiquement, incomplet, non établi pour le chemin). Qualifier mutation partagée, remplacement local, suppression, référence échappée, gadget sans source et donnée propre ; prouver les préconditions et les liens inter-fichiers `fichier:ligne`. Conserver des références hors ligne attribuées et un corpus indépendant dédupliqué par mécanisme/rapport. Aucun payload, modification réelle de prototype, navigateur, application, dépendance exécutée ou scanner actif.

## Consequences

La revue porte sur merge, path setters/unsetters, parseurs, dictionnaires et lectures héritées, y compris les bibliothèques qui exposent seulement une primitive. Les validations de clés sont évaluées à chaque niveau après transformation, et la sémantique du runtime/build est déterminante. Les effets DOM, exécution, réseau, autorisation, disponibilité et fuite restent des chaînes à démontrer et à router vers les revues dédiées. Le stockage natif Flutter/Dart et les tableaux PHP ne sont pas assimilés aux objets JS. L'évaluation sur scénarios synthétiques n'établit ni performance sur code réel ni exploitabilité observée. La documentation doit signaler les versions et consommateurs inconnus plutôt que déduire la portée du titre d'un avis.

Complète [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0003](0003-static-security-review-scope.md), [ADR-0009](0009-offline-skill-references.md), [ADR-0011](0011-conditional-primary-source-consultation.md) et [ADR-0016](0016-static-authorization-review.md).
