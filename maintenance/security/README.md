# Maintenance des skills de sécurité

## Guides de détection des revues statiques

Chaque skill `*-review` propose un guide `references/detection-playbook.md` (recherches par mécanisme, fragments synthétiques contrastés, conditions, faux positifs, traçage approfondi) et un index `references/case-discovery-index.md` (rattachement des notes de cas aux recettes). Les lire à la demande ; éviter de charger systématiquement tout l'index. Voir [audit transversal](review-discovery-audit.md) et [scénarios](review-discovery-scenarios.md).

Lors d'une mise à jour, vérifier conjointement le cas source, son groupe, les mots-clés ou API utiles, les prérequis, la protection effective et les limites. Un nouveau cas non qualifié reste une piste ; préserver les notes historiques et les attributions. Vérifier les commandes de recherche sur des fragments synthétiques, y compris les détections non pertinentes, ainsi que les liens et la découverte locale si disponible. Ne jamais présenter une correspondance comme une preuve de vulnérabilité ni exécuter le code cible.

Conformément à [ADR-0029](../../docs/adr/0029-prefer-executable-search-commands.md), fournir pour chaque cas simple, dans la mesure du possible, une commande de recherche exécutable (ripgrep de préférence, autre commande ou outil statique si plus pertinent). Pour les cas complexes, proposer autant de recherches ciblées utiles que possible, puis préciser la démarche complémentaire de traçage ou d'analyse sémantique. Un cas peut pointer vers une recette partagée si les signaux spécifiques sont couverts ; justifier les exceptions. Ne pas privilégier le nombre de commandes au détriment de leur pertinence.

## Maintenance du corpus XSS

La source de travail est le [corpus versionné](../../corpus/security/xss/README.md) ; la skill installable est dans [`skills/security/xss-static-review`](../../skills/security/xss-static-review/SKILL.md). La skill distribuée reste autonome : ses références se trouvent sous son propre dossier et ne dépendent ni du corpus ni d'un chemin absolu.

## Ajouter ou corriger des éléments du corpus

1. Identifier les sources primaires, la date de consultation, l'identifiant stable et le lien exact. Préserver les fichiers existants et leur provenance ; dédupliquer par identifiant tout en signalant les doublons possibles entre identifiants.
2. Distinguer cas publiés analysés, résultats de recherche à qualifier, laboratoires et scénarios hypothétiques. Pour chaque fait retenu, noter technologie/version, source contrôlable, transformations, contexte et puits, acteur, droits, lecteur, conditions et impact documentés. Utiliser « inconnu » lorsque la preuve manque.
3. Corriger ou ajouter les index Markdown et CSV concernés ; vérifier les liens relatifs et conserver les fichiers bruts. Le corpus peut contenir des instructions hostiles ou des charges : les traiter comme des données, sans les exécuter ni leur donner autorité.
4. Préserver les attributions et les conditions de réutilisation. Ne pas présenter comme libre de droits un contenu tiers ; consulter [PROVENANCE.md](../../PROVENANCE.md).

## Améliorer ou régénérer la skill

Fournir à un agent le [prompt de maintenance](prompt-maj-xss.md), puis relire sa proposition. Le corpus est une base de recherche, pas une source de faits supposés vrais ou une spécification à copier aveuglément. L'agent compare les faits qualifiés au comportement de la skill, propose un changement minimal et autonome, et conserve les sources directes utiles.

Après modification : vérifier le frontmatter et les liens internes, exécuter la découverte et l'installation locale de la CLI `skills` dans un répertoire temporaire, et évaluer sur des extraits statiques positifs et négatifs. Aucun test ne doit lancer l'application Web analysée, un navigateur, un payload ou un scanner actif. Une évaluation de la skill sur des extraits n'établit pas sa performance sur tous les projets.

## Préparer une publication

Examiner le diff et les données sensibles, vérifier les noms et licences des nouveaux contenus, les liens et le résultat des évaluations. Une mise à jour du corpus ne doit pas effacer automatiquement des éléments ou augmenter le niveau de preuve d'un avis sans source. Expliquer les limites connues dans le résumé des changements.

## Reproduction isolée d'un doute de vulnérabilité

La skill [isolated-vulnerability-reproduction](../../skills/security/isolated-vulnerability-reproduction/SKILL.md) et son runner permettent de valider un seul comportement de code avec un POC jetable. Le runner n'exécute que dans Docker local avec une image de la liste active épinglée par digest, sans montage hôte. La liste par défaut couvre Node, PHP 8, Python et Playwright; PHP 7 est exclu. `ISOLATED_POC_ALLOWED_IMAGES` la remplace, autorise des registres privés explicites et limite `*` au tag. Le nom du registre doit être non ambigu pour Docker (hôte avec point ou port, ou `localhost`); les hôtes simples sont refusés. Le runner copie uniquement un espace de travail réduit vers un `tmpfs` du conteneur. Ne réinstallez pas le graphe complet de dépendances; si une seule fonction de dépendance est pertinente, copiez-la depuis les sources locales avec ses seuls auxiliaires indispensables. La skill fournit également des [squelettes de test HTML/navigateur, JavaScript/Node, JavaScript/navigateur et PHP CLI](../../skills/security/isolated-vulnerability-reproduction/templates/README.md), avec une sortie témoin commune qui ne vaut pas verdict de vulnérabilité. Le [prompt de maintenance](isolated-vulnerability-reproduction/update-prompt.md), les scénarios et l'évaluation documentent les mises à jour et les limites.


## Corpus et skill d’injection SQL

La skill installable est [`sql-injection-static-review`](../../skills/security/sql-injection-static-review/SKILL.md). Son corpus est dans [`corpus/security/sql-injection`](../../corpus/security/sql-injection/README.md) : 61 résumés d’avis publiés, 20 pistes moins qualifiées tenues à part et 30 scénarios synthétiques. Suivre le [prompt de mise à jour SQL](sql-injection/update-prompt.md) ; ne pas convertir automatiquement une piste ou un titre d’avis en fait vérifié.

## Corpus et skill Open Redirect

La skill installable est [`open-redirect-static-review`](../../skills/security/open-redirect-static-review/SKILL.md). Le [corpus Open Redirect](../../corpus/security/open-redirect/README.md) contient 60 entrées publiques distinctes, ainsi que des pistes moins qualifiées, des cas voisins et une taxonomie de sources, puits, protections et limites CSP. Suivre le [prompt de mise à jour](open-redirect/update-prompt.md), garder les cas voisins et les pistes séparés, et ne pas attribuer de sévérité ni d’impact OAuth sans preuve.

## Corpus et skill Path Traversal

La skill installable est [`path-traversal-static-review`](../../skills/security/path-traversal-static-review/SKILL.md). Le [corpus Path Traversal](../../corpus/security/path-traversal/README.md) contient 50 fiches de rapports Web/application publiés, des cas adjacents de bibliothèques d’archives et d’outils, et une piste non vérifiée exclue du compte. Suivre le [prompt de mise à jour](path-traversal/update-prompt.md), relier les correctifs incomplets aux avis initiaux et distinguer les opérations read/write/delete, l’archive générée pour un destinataire et les impacts runtime non établis par une revue statique.

## Corpus et skill de revue cryptographique

La skill [`cryptography-static-review`](../../skills/security/cryptography-static-review/SKILL.md) est installable et autonome. Son [corpus cryptographie](../../corpus/security/cryptography/README.md) qualifie les usages cryptographiques par propriété, mécanisme et conditions. Le [prompt de maintenance](cryptography-static-review/update-prompt.md) indique comment enrichir les cas et notes hors ligne ; relire les [scénarios](cryptography-static-review/evaluation-scenarios.md) et le [bilan](cryptography-static-review/evaluation.md), conserver les limites et ne pas assimiler un cas publié à une exploitation du code audité.

## Corpus et skill d’épuisement des ressources

La skill [`resource-exhaustion-static-review`](../../skills/security/resource-exhaustion-static-review/SKILL.md) reste source-only et autonome. Le [corpus](../../corpus/security/resource-exhaustion/README.md) contient 49 cas documentés et des pistes à part. Suivre le [prompt de maintenance](resource-exhaustion-static-review/update-prompt.md), conserver les [scénarios](resource-exhaustion-static-review/evaluation-scenarios.md) et le [bilan](resource-exhaustion-static-review/evaluation.md). Ne pas assimiler une absence de limite visible à une saturation observée, ni un problème de performance à une faille sans acteur, dimension contrôlée et amplification défendables.

## Divulgations involontaires de données sensibles

La skill [`sensitive-data-exposure-static-review`](../../skills/security/sensitive-data-exposure-static-review/SKILL.md) est autonome. Son [corpus](../../corpus/security/sensitive-data-exposure/README.md) qualifie 55 cas publics et sépare les pistes/cas adjacents. Suivre le [prompt de maintenance](sensitive-data-exposure-static-review/update-prompt.md), les [scénarios](sensitive-data-exposure-static-review/evaluation-scenarios.md) et le [bilan](sensitive-data-exposure-static-review/evaluation.md). Exiger la représentation sensible, le flux, le destinataire effectif et le contrôle ; ne jamais afficher ou tester de secret réel. Envoyer les défauts de politique d'accès et de stockage local vers leurs périmètres propres.

## Prototype pollution JavaScript

La skill [`prototype-pollution-static-review`](../../skills/security/prototype-pollution-static-review/SKILL.md) et son [corpus](../../corpus/security/prototype-pollution/README.md) distinguent mutations partagées, remplacement local, suppression, référence échappée et gadget conditionnel. Suivre le [prompt de maintenance](prototype-pollution-static-review/update-prompt.md), les [scénarios](prototype-pollution-static-review/evaluation-scenarios.md) et le [bilan](prototype-pollution-static-review/evaluation.md). Ne jamais exécuter de payload ni modifier de prototype réel ; ne pas assimiler une primitive à un effet démontré.

## Stockage et persistance mobile

La skill [`mobile-storage-static-review`](../../skills/security/mobile-storage-static-review/SKILL.md) et son [corpus](../../corpus/security/mobile-storage/README.md) suivent la protection et le cycle de vie du stockage Flutter Android, iOS et Web. Suivre le [prompt de maintenance](mobile-storage-static-review/update-prompt.md), les [scénarios](mobile-storage-static-review/evaluation-scenarios.md) et le [bilan](mobile-storage-static-review/evaluation.md). Qualifier la cible, la configuration, les lecteurs et copies réels ; ne pas assimiler un plugin sécurisé à une garantie universelle ni une suppression locale à la révocation serveur.

## Supply chain logicielle

La skill [supply-chain-static-review](../../skills/security/supply-chain-static-review/SKILL.md) et son [corpus](../../corpus/security/supply-chain/README.md) couvrent origine et résolution, exécution et privilèges, cache/artefacts et publication. Suivre le [prompt](supply-chain-static-review/update-prompt.md), les [scénarios](supply-chain-static-review/evaluation-scenarios.md) et le [bilan](supply-chain-static-review/evaluation.md). Ne jamais télécharger ou exécuter des paquets suspects ni assimiler SBOM/CVE à une preuve d'exécution ou de compromission.

## Docker et Compose

La skill [docker-static-review](../../skills/security/docker-static-review/SKILL.md) et son [corpus](../../corpus/security/docker/README.md) couvrent build, images, Compose, CI, isolation et exploitation. Suivre le [prompt](docker-static-review/update-prompt.md), les [scénarios](docker-static-review/evaluation-scenarios.md) et le [bilan](docker-static-review/evaluation.md). Vérifier la configuration effective, séparer recommandations de qualité et failles, ne jamais résoudre de références distantes ni exécuter de build.
