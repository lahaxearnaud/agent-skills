# ADR-0026: Revue statique du stockage et de la persistance mobile

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Le [ticket #7](https://github.com/lahaxearnaud/agent-skills/issues/7) couvre les données sensibles localement persistées dans Flutter/Dart Android, iOS et Web. Les mêmes APIs Dart peuvent choisir des backends et protections différents. Chiffrer un store n'empêche ni une clé embarquée, ni une copie résiduelle en cache, ni un transfert de sauvegarde incorrectement configuré, ni une erreur de purge au changement de compte.

## Decision

Ajouter `mobile-storage-static-review`, autonome et source-only. Tracer représentation et classification, API/wrapper, backend/version/cible effectifs, emplacement, accès/backup/chiffrement/clé, lecteur et cycle de vie. Qualifier séparément la faiblesse de stockage établie, le candidat incomplet et l'absence de preuve pour le chemin, en explicitant les effets et préconditions sans présumer root/jailbreak, XSS ou contournement du sandbox. Exiger les preuves inter-fichiers `fichier:ligne`. Conserver corpus indépendant et références attribuées hors ligne, distinguer correctifs de plugins, cas transposables et pistes. Aucun émulateur, extraction de données, décompilation, exécution de cible, scanner actif ni secret réel affiché.

## Consequences

Analyser préférences, DB/fichiers, caches, stockage natif sécurisé, backup et transfert, Keychain/accessibility/groupes, Web local/session storage/IndexedDB/cache/cookies, migrations et logout. Le stockage privé a des contrôles pertinents qui dépendent du modèle de menace ; supprimer une valeur locale ne révoque pas un token serveur et un résultat de lecture null ne démontre pas une suppression. Les fuites vers un destinataire externe, primitives crypto et erreurs d'autorisation restent orientées vers leurs skills dédiées. Le corpus comprend des défauts de cycle de vie documentés qui ne sont pas des CVE, et les mécanismes non-Flutter ne deviennent pertinents que si le code sélectionne une frontière comparable. Les scénarios statiques n'établissent ni une exploitation ni une performance de détection générale.

Complète [ADR-0002](0002-corpus-evidence-and-provenance.md), [ADR-0003](0003-static-security-review-scope.md), [ADR-0009](0009-offline-skill-references.md), [ADR-0011](0011-conditional-primary-source-consultation.md), [ADR-0022](0022-static-cryptography-review.md) et [ADR-0024](0024-static-sensitive-data-exposure-review.md).
