# ADR-0022: Revue statique des usages cryptographiques

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Les applications PHP/Symfony, Vue/JS et Flutter/Dart peuvent utiliser une primitive correcte mais perdre la garantie attendue par un mauvais assemblage : représentation signée différente des données consommées, mauvaise sélection de clé, chiffrement sans intégrité, nonce réutilisé, dérivation faible ou échec de vérification traité comme un succès. L'objectif du [ticket #3](https://github.com/lahaxearnaud/agent-skills/issues/3) est d'analyser ces flux sans prétendre avoir exécuté une attaque ni assimiler tout usage cryptographique à une vulnérabilité.

## Decision

Ajouter une skill autonome `cryptography-static-review`, source-only. Définir la propriété attendue et tracer acteur, données/clé/nonce, primitive et paramètres, octets authentifiés, enveloppe, vérification et consommateur. Couvrir confidentialité/intégrité/authenticité, séparation des clés et usages, aléa, KDF, tokens et canaux secondaires conditionnels. Séparer défaut établi statiquement, candidat incomplet et faiblesse non établie sur le chemin. Les conclusions d'exploitation restent distinctes des observations de code.

Le package contient les notes attribuées nécessaires hors ligne, des contre-exemples et des règles spécifiques par famille et runtime. Le corpus indépendant qualifie les cas publics, pistes et limites ; l'objectif indicatif de 40–60 cas du ticket ne justifie aucune extrapolation. Évaluer sur des extraits statiques positifs, négatifs et incomplets, sans lancer l'application, des sondes, des scanners ou des mesures temporelles.

## Consequences

La revue vérifie les chemins inter-fichiers et inter-langages, y compris les producteurs et consommateurs alternatifs. Elle ne remplace ni la revue des autorisations, ni la gestion fonctionnelle des sessions/tokens, ni les audits de stockage mobile, de fuite de données ou de supply chain. Une clé publique légitime, un digest de jeton aléatoire ou CBC sous une enveloppe authentifiée ne sont pas automatiquement des failles. Les effets conditionnels et versions/configurations inconnues doivent rester explicites. Le corpus et l'évaluation restent maintenables séparément.

Complète [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0003](0003-static-security-review-scope.md), [ADR-0009](0009-offline-skill-references.md) et [ADR-0011](0011-conditional-primary-source-consultation.md).
