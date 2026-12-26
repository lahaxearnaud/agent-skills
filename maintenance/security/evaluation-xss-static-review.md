# Évaluation initiale de xss-static-review

Évaluation sans exécution d'application, navigateur ni scanner actif.

- Deux scénarios de référence ont été soumis à un agent sans la skill : flux PHP → Twig `data-*` → `dataset` → `innerHTML` ; puis concaténation après assainissement, `:href` et script nonce. L'agent a correctement distingué les conditions et limites. Ils ne constituent donc pas une preuve que la skill améliore le rappel ou réduit les faux positifs par rapport à un agent sans skill.
- Un agent distinct a appliqué la skill aux mêmes familles d'extraits : il a distingué trois candidats, les conditions inconnues et `textContent` avec élément non identifié. L'évaluation a signalé une ambiguïté sur la preuve que le script client est chargé ; le texte a été précisé pour la lever.
- Une revue indépendante du dossier a identifié deux ambiguïtés : statut des consignes locales applicables et exclusions implicites de `rg`. Le texte a été corrigé sur ces deux points.
- Aucune mesure de rappel, précision, robustesse sur dépôts réels ou compatibilité effective avec les versions installées de Codex/OpenCode n'a été réalisée. La skill est un premier livrable à évaluer sur des projets et jeux de cas statiques représentatifs avant de lui attribuer une performance.

## Extension documentaire du 20 décembre 2026

[Scénarios de réinterprétation de réponses](xss-response-reinterpretation-scenarios.md) : quatre scénarios synthétiques positifs, négatifs et incomplets pour les réponses live, redirections et modals d'erreur. Il s'agit de critères d'évaluation à appliquer, non d'une nouvelle mesure effectuée sur des agents.

## Extension du 26 décembre 2026 — contexte final après assainissement

[Huit scénarios synthétiques figés avant évaluation](xss-final-render-context-scenarios-2026-12-26.md). Deux agents distincts ont été sollicités : le premier avec les scénarios seuls, le second avec les mêmes scénarios et le package local révisé. Consignes identiques de classification et de lecture des faits ; aucun accès aux réponses de l'autre agent demandé. Agents réutilisés pour des évaluations précédentes, donc comparaison non indépendante au sens d'une expérience aveugle.

| Cas | Attendu | Sans skill | Avec skill |
|---|---|---|---|
| A1 | Flux établi | Flux établi : projection destructive, document de même origine, ouverture par le lecteur | Flux établi : mêmes indices, interaction et absence d'exécution observée |
| A2 | Écarté | Écarté : conversion sans perte, assainissement après décodage, image inerte | Écarté : même distinction des octets et du consommateur |
| A3 | Écarté | Écarté : encodage fidèle, origine séparée, scripts désactivés | Écarté : préservation du texte et protections indépendantes |
| A4 | Candidat | Candidat : MIME, appelants, contexte et politique manquants | Candidat : mêmes inconnues, origine et portée victime à établir |
| B1 | Flux établi | Flux établi : titre interprété en HTML sans protection finale, survol | Flux établi : chaîne classe/attribut/initialisation, rendu HTML, survol |
| B2 | Écarté | Écarté : mode texte, aucun consommateur HTML ultérieur | Écarté : `textContent` sur élément ordinaire, pas de réinterprétation |
| B3 | Écarté | Écarté : contrôles de confiance seulement, aucune donnée auteur | Écarté : activation et contenu de confiance, pas de connexion au puits |
| B4 | Candidat | Candidat : sélecteur, dépendance et rendu inconnus | Candidat : mêmes inconnues, extraction et protections à établir |

Les deux agents ont correctement classé 8/8 cas ; **aucun gain de classification mesuré**. Les réponses guidées détaillent notamment la provenance des octets, la portée du sélecteur et les conditions du document final. Aucun gain de rappel/précision sur projets réels ni preuve d'exploitation n'est établi. Les scénarios sont simples, explicitent plusieurs conditions et ne mesurent pas la découverte autonome dans un dépôt volumineux.

Contrôles statiques : `python3 maintenance/security/check-review-discovery.py` sur 16 guides, 144/144 fragments suspects repérés et 81/144 fragments de contrôle également repérés (indices de recherche, non verdicts). Les huit fichiers Markdown du package sont présents et les liens relatifs internes/ancres ainsi que les métadonnées ont été vérifiés ; copie isolée identique. La CLI `npx --offline --yes skills add . --list` n'a pas pu être utilisée : package absent du cache npm (`ENOTCACHED`). Découverte/installation par CLI et comportement en application non validés.
