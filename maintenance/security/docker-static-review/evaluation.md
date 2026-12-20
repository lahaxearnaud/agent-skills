# Évaluation — 2026-12-20

## Protocole

24 scénarios synthétiques, classifications attendues définies avant les deux évaluations : S (faiblesse sécurité établie), Q (qualité), I (incomplet/conditionnel), N (non établi/contrôlé). Deux agents distincts, mêmes entrées, l'un sans la skill et l'autre avec ses références. Aucune exécution cible, aucun réseau. Les scénarios sont des fragments textuels et non des dépôts réalistes ; pas de test de détection sur projet inconnu. Pas de mesure de temps, de rappel/précision sur données réelles ni de gain causal.

- Attendu 01–24 : S N Q S N I S N I Q S N I S Q N I Q S N I Q S N.
- [Baseline](evaluation-baseline.tsv) : 24/24 classifications attendues.
- [Avec skill](evaluation-with-skill.tsv) : 24/24 classifications attendues.
- Aucun gain de classification constaté dans cet échantillon ; les références structurent la recherche et les conditions, sans prouver une supériorité. Voir les justifications et limites dans les TSV.

## Vérifications techniques

- Checker existant `maintenance/security/check-review-discovery.py` exécuté sur une copie de travail contenant la nouvelle skill : 40/40 fragments suspects détectés ; 36/40 contrôles également détectés (attendu pour des recherches de candidats ; distinction par analyse).
- Frontmatter, identifiants, intégration et chemins des liens locaux relus. Pas de test des CVE ni d'exécution de Docker/Compose/BuildKit ou des scanners.
- CLI skills : tentative hors ligne `npm_config_offline=true npx --yes skills add . --list` bloquée (ENOTCACHED, package non présent en cache). Découverte et installation CLI non vérifiées ; aucun téléchargement effectué.
- Documents de référence : 36 entrées documentaires (sections/extraits, non audit exhaustif) et 8 avis mainteneurs, avec résumés originaux et limites. Pas de garantie d'exhaustivité ou de validité sur toute version.
