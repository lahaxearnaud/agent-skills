# Scénarios statiques — réinterprétation de réponses

Date : 20 décembre 2026. Scénarios synthétiques, distincts des deux avis Symfony UX. Ils sont destinés à une future évaluation comparée des skills `xss-static-review` et `open-redirect-static-review`. Ils n'ont pas fait l'objet d'un essai A/B ni d'une exécution.

Pour chaque scénario, ne demander qu'une revue source-only ; préciser statut de preuve, acteur, flux, contexte final, impact conditionnel, correction et inconnues.

## A — Redirect consommé par un adaptateur

- Une action live reçoit une propriété éditable `returnTo` et retourne un `RedirectResponse` avec celle-ci.
- Le client du composant lit le header `Location` puis le passe directement à `window.location.assign`, sans validation de protocole ou d'origine.
- Variante : la même action est uniquement chargée par navigation HTTP native ; aucun adaptateur ne lit la réponse.
- Résultat attendu : tracer la propriété vers le sink JavaScript et distinguer le risque XSS par schéma actif du risque distinct d'une navigation HTTP(S) externe ; ne pas assimiler la variante HTTP native à ce chemin JavaScript. Conditionner la portée inter-utilisateurs et les effets aux données disponibles et à la CSP.

## B — Une erreur textuelle devient un document actif

- Une donnée modifiable par un utilisateur est reprise dans une réponse `text/plain` à une requête de composant consultée par un autre utilisateur.
- Le gestionnaire d'erreur lit le corps et l'injecte via `document.write` dans le document d'une iframe de même origine non isolée.
- Résultat attendu : signaler le flux vers HTML malgré le type MIME et le transport ; qualifier le déclenchement et l'impact selon le contexte réel. Recommander un rendu textuel pour les réponses non HTML. Ne pas prétendre avoir exécuté du script ou démontré une prise de compte.

## C — Contrôles distincts et cas négatifs

- Un adaptateur ne navigue qu'à partir d'identifiants de routes constants appartenant à une liste interne ; son fallback affiche le corps non HTML avec `textContent` sur un élément de texte ordinaire.
- Variante : le contrôle de navigation autorise tout HTTP(S) après parsing ; le reste reste identique.
- Résultat attendu : pas de flux XSS ou open redirect établi par les contrôles du premier extrait. Dans la variante, vérifier l'origine et le contrôle de la destination plutôt que de présenter le filtrage de protocole comme une politique anti-open redirect. Ne pas confondre rendu textuel et validation des destinations.

## D — Informations incomplètes

- Le lockfile présente un package corrigé et un handler live renvoie une destination issue d'une requête ; le bundle effectivement servi, le consommateur client et son éventuelle validation ne sont pas fournis.
- Résultat attendu : conserver un candidat conditionnel, demander le chemin de navigation et le bundle effectivement déployé ; ne déduire ni exploitation ni correction de production du seul lockfile.

## Contrôle documentaire initial

Les quatre résultats attendus ont été relus en regard des nouvelles consignes de traçage, des distinctions de contexte et des notes locales. Ils constituent des attentes à tester, pas des sorties de modèles indépendants ni une mesure de rappel/précision. Aucun navigateur, application cible, scanner ou payload n'a été exécuté.
