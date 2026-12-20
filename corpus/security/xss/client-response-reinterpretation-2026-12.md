# Réinterprétation de réponses HTTP par les composants JavaScript

Consultation : 20 décembre 2026. Deux avis éditeur distincts du 16 décembre et leurs correctifs publics 3.x ont été consultés. Ces ajouts documentaires ne modifient pas les totaux des index historiques et ne représentent pas une reproduction indépendante.

## CVE-2026-152733 — Navigation d'un composant live

- Source primaire : [avis Symfony, Fabien Potencier, 16 décembre 2026](https://symfony.com/blog/cve-2026-152733-xss-in-symfony-ux-live-component-via-redirects-of-live-actions-to-javascript-urls) ; [correctif 3.x](https://github.com/symfony/ux/commit/05581cdd2dc518f2a7293ad0022aabc591baa311).
- Versions de `symfony/ux-live-component` affectées selon l'avis : `>=2.0.0,<2.36.5` et `>=3.0.0,<3.9.1`. Corrections : 2.36.5 et 3.9.1.
- Conditions et flux : une action ou un listener live retourne une destination alimentée par une donnée influençable (par exemple une propriété modifiable ou liée à l'URL). Le client JavaScript interprète la destination comme une navigation scriptée. Le comportement ne se confond pas avec celui d'une réponse HTTP 3xx native.
- Impact attribué : XSS dans la session où s'exécute le composant. Le mode précis de livraison à une victime, le rôle et la politique CSP doivent être établis dans le projet audité.
- Correction : analyse de l'URL en contexte navigateur, rejet des protocoles autres que HTTP(S) ; reconstruction des assets compilés. Cette correction ne valide pas à elle seule une origine de destination.
- Leçon de revue : cartographier le consommateur final d'un redirect sur les chemins AJAX, SPA et live. Une destination contrôlée ne suffit pas à démontrer une exécution JavaScript ; si le client est absent, conserver l'incertitude.

## CVE-2026-152734 — Modal d'erreur et contexte HTML

- Source primaire : [avis Symfony, Fabien Potencier, 16 décembre 2026](https://symfony.com/blog/cve-2026-152734-xss-in-symfony-ux-live-component-via-text-and-json-responses-that-the-error-modal-parses-as-html) ; [correctif 3.x](https://github.com/symfony/ux/commit/058d982a1cc1099f45c5a9c6e65878f3268879c5).
- Versions affectées selon l'avis : `>=2.5.0,<2.36.5` et `>=3.0.0,<3.9.1`. Corrections : 2.36.5 et 3.9.1.
- Conditions et flux : une réponse qui n'est pas un composant contient du texte influençable. Le modal d'erreur, activé par défaut y compris en production, consomme le corps et l'interprète dans un document iframe de même origine sans respecter le contexte annoncé par le serveur. Le cas nécessite que la victime déclenche la requête ; un chargement automatique ou un polling peut également la déclencher.
- Impact attribué : exécution JavaScript dans la session de la victime avec accès au document parent dans le contexte décrit. Ne pas généraliser à toutes les iframes ou à toutes les politiques CSP.
- Correction : réserver l'interprétation HTML aux réponses HTML de même origine non présentées comme pièces jointes ; rendre les autres comme texte. Cela ne garantit pas la sûreté d'un corps HTML non fiable.
- Leçon de revue : suivre les corps de réponse jusqu'aux vues de secours ou d'erreur, vérifier chaque branche et les propriétés du document final ; ni JSON ni type MIME ne garantissent un rendu textuel par un adaptateur client.

## Limites et déduplication

Les deux avis portent sur des mécanismes distincts dans le même package et la même vague de correctifs : changement de sémantique de navigation et changement de grammaire de contenu. Le premier est également pertinent pour la frontière Open Redirect/XSS, sans compter comme une nouvelle fuite de navigation HTTP(S) autonome. Les résultats ne prouvent ni le contrôle d'une entrée dans une application particulière, ni le déploiement d'un bundle affecté. Aucune application, navigateur, charge de test ou scanner n'a été exécuté. Les URLs servent à l'attribution et à la vérification ; aucune page ni charge d'exploitation n'est recopiée.
