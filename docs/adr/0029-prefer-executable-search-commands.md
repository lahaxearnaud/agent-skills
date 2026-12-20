# ADR-0029: Privilégier les commandes de recherche exécutables dans les skills de revue

- **Status:** Proposed
- **Date:** 2026-12-20
- **Decision owners:** Repository maintainers

## Context

Les skills de revue doivent permettre à un agent de localiser rapidement les zones de code à examiner, sans lui demander de traduire systématiquement des descriptions générales en recherches concrètes. Certaines vulnérabilités ont des signatures simples ; d'autres nécessitent une analyse sémantique ou inter-fichiers. Une commande de recherche est un moyen de découverte, non une preuve de vulnérabilité.

## Decision

- Pour toute création ou mise à jour d'une skill `*-review`, fournir, dans la mesure du possible, **au moins une commande de recherche concrète et exécutable pour chaque cas simple** ou mécanisme facilement repérable dans les sources, templates, manifestes ou configurations.
- Privilégier `rg` (ripgrep), sans en faire une dépendance obligatoire. Utiliser une autre commande ou un outil de recherche statique disponible lorsque cela est plus approprié : `grep`, `git grep`, `find`, recherche de symboles ou recherche structurelle, par exemple. Une alternative pertinente vaut mieux qu'une expression régulière artificielle.
- Pour les cas complexes, fournir également le maximum de recherches utiles : points d'entrée, API sensibles, paramètres, transformations, wrappers, protections, appels et consommateurs. Décrire ensuite la méthode complémentaire nécessaire pour établir les liens (navigation de symboles, analyse AST, analyse de flux interprocédurale, lecture de configuration ou de dépendances, raisonnement manuel). Ne pas imposer une chaîne de commandes incapable de représenter le mécanisme.
- Appliquer cette règle à chaque cas documenté : une recette partagée est acceptable si elle couvre effectivement les signaux du cas et si l'index précise comment l'utiliser pour celui-ci. Si aucune recherche pertinente ne peut être proposée, expliquer brièvement pourquoi et indiquer comment localiser ou examiner le chemin.
- Donner des commandes adaptées aux technologies couvertes, limiter les recherches bruyantes aux fichiers ou surfaces pertinents et expliquer les résultats attendus, les faux positifs et les limites. Vérifier la syntaxe et, lorsque possible, la découverte sur un exemple synthétique. Ne pas exécuter le code cible ou des charges, installer des outils non autorisés ni afficher de secrets. Les recherches restent compatibles avec les contraintes de la skill et la disponibilité locale des outils.

## Consequences

- Une skill ne doit pas se limiter à des listes d'API ou à des conseils abstraits lorsque des recherches directement utilisables sont possibles.
- Les commandes accélèrent l'inventaire des candidats ; elles ne remplacent ni l'analyse complète des flux, ni la vérification des contrôles et des préconditions, ni le jugement de l'agent. L'absence de correspondance ne garantit pas la sécurité.
- La qualité se mesure à la pertinence et à la réutilisabilité des recherches, pas à leur nombre brut. Les guides opérationnels et les index de cas définis par [ADR-0028](0028-review-detection-playbooks.md) sont les supports privilégiés pour maintenir ces commandes.
