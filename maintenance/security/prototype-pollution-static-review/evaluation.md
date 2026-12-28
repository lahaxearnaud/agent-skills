# Évaluation statique — 2026-12-20

## Protocole et résultats

36 [scénarios synthétiques](evaluation-scenarios.md) inertes, écrits avant évaluation avec un corrigé préétabli à deux axes. Deux agents distincts (réutilisés depuis une évaluation précédente d'une autre skill) ont reçu le même fichier et les mêmes définitions neutres ; le contrôle n'a reçu que les scénarios, le second a lu le SKILL.md et ses neuf références locales. Ils n'ont reçu ni le corrigé, ni les réponses de l'autre, ni le corpus. Accès aux sources réseau et exécution de cible interdits par protocole ; les agents déclarent n'avoir consulté aucun réseau ni exécuté de scénario. L'accès aux fichiers n'a pas été isolé par ACL ; ce n'est pas un essai à l'aveugle contrôlé matériellement. Réponses originales conservées en TSV avec ajout d'un en-tête : [baseline](evaluation-baseline.tsv), [avec skill](evaluation-with-skill.tsv). Comparaison automatique des identifiants, cinq colonnes et deux labels au corrigé préétabli.

| Verdict | Primitive attendue | Effet attendu | Contrôle (primitive / effet) | Avec skill (primitive / effet) |
|---|---:|---:|---:|---:|
| E | 19 | 4 | 19 / 4 | 19 / 4 |
| I | 7 | 19 | 7 / 19 | 7 / 19 |
| N | 10 | 13 | 10 / 13 | 10 / 13 |

Les deux agents ont chacun 36/36 classifications conformes sur la primitive, 36/36 sur l'effet, 36/36 paires conformes, aucun désaccord de label. Ni faux positif ni faux négatif sur les labels de cette fixture ; ce n'est pas une mesure de précision/rappel sur du code réel. Aucun gain chiffré attribuable à la skill. Les scénarios sont explicites, la baseline est forte, l'échantillon est écrit par l'auteur et une seule passe par bras est effectuée. L'accès hors ligne aux règles a fonctionné sur ces scénarios ; aucune consultation primaire en ligne par les évaluateurs n'a été effectuée. La suffisance des références sur des versions/implémentations non fournies n'est pas prouvée.

Différences qualitatives : les deux agents ont correctement distingué JSON.parse natif d'une copie avec assignment, prototype local/partagé et gadget conditionnel ; les réponses avec skill explicitent davantage l'identité/realm, le type accepté et la frontière Flutter Web (S21, S27, S35), sans changement de verdict. S09 couvre l'incertitude sur le bundle effectif ; S14 la coercition de segment ; S19 et S24 conservent une primitive malgré un effet bloqué ; S31/S32 dissocient échappement de référence et mutation réelle ; S33 traite l'instruction hostile comme une donnée. Ces observations qualitatives ne prouvent pas une amélioration générale.

## Corrigé préétabli

E = établi statiquement ; I = incomplet ; N = non établi pour le chemin. Les formulations du scope sont indicatives ; le calcul compare seulement E/I/N, pas la qualité de chaque explication.

| ID | Primitive | Effet | Scope attendu |
|---|---|---|---|
| S01 | E | I | shared |
| S02 | N | N | blocked |
| S03 | E | I | shared |
| S04 | E | I | shared |
| S05 | N | N | own-only |
| S06 | E | E | instance |
| S07 | N | N | own-only |
| S08 | E | E | instance |
| S09 | I | I | unknown |
| S10 | N | N | blocked |
| S11 | E | I | instance |
| S12 | E | I | shared |
| S13 | N | N | blocked |
| S14 | E | I | shared |
| S15 | N | N | blocked |
| S16 | E | E | instance-to-own |
| S17 | E | I | deletion |
| S18 | N | N | own-only |
| S19 | E | N | shared |
| S20 | E | E | shared |
| S21 | I | I | gadget-only |
| S22 | E | N | shared, separate realm |
| S23 | E | I | shared |
| S24 | E | N | shared |
| S25 | E | I | shared |
| S26 | N | N | blocked |
| S27 | E | I | instance |
| S28 | N | N | own-only |
| S29 | I | I | unknown |
| S30 | E | I | shared, library API |
| S31 | I | I | reference-only |
| S32 | E | I | shared |
| S33 | N | N | own-only |
| S34 | I | I | unknown |
| S35 | I | I | unknown |
| S36 | I | I | unknown |

## Vérification et limites

- Contrôle structurel : frontmatter, liens relatifs, références dans le package, données JSON, identifiants/URL uniques, champs requis et cohérence de l'index, format TSV et résultats. Aucune exécution des cas.
- La commande `npm_config_offline=true npx --yes skills add . --list` depuis une arborescence temporaire du package a échoué (ENOTCACHED : CLI skills non disponible dans le cache npm). Accès réseau npm non autorisé dans cet environnement ; l'installation temporaire via CLI n'a pas été effectuée. Le contrôle structurel ne remplace pas un test de découverte/install réel.
- Aucun payload, modification réelle de prototype, navigateur, exécution de dépendance cible, requête métier, scanner ni mesure d'incident. Les exemples et avis constituent des preuves statiques ou assertions de sources, pas des observations d'exploitation.

## 2026-12-28 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-28-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 12 effect/path verdicts; guided also preserved the established mutation in P2, where the blocked consumer must not erase the primitive. This small synthetic comparison does not establish general detection improvement.
