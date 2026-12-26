# Réinterprétation après assainissement — veille du 26 décembre 2026

Deux cas publics retenus pour leur apport à la revue statique, au-delà de la présence d'un assainisseur ou d'un élément HTML apparemment inoffensif. Les publications CVE du 25 décembre déclenchent cette qualification ; l'avis PrivateBin est antérieur. Les deux identifiants GHSA éditeurs et leurs alias CVE ne constituent que deux cas distincts, hors index historiques.

## CVE-2026-159583 — PrivateBin : projection Unicode vers des octets

- [Avis éditeur GHSA-6vvp-q86m-cp8q, 4 novembre 2026](https://github.com/PrivateBin/PrivateBin/security/advisories/GHSA-6vvp-q86m-cp8q) ; [fiche CVE publiée le 25 décembre](https://github.com/advisories/GHSA-pvmm-c895-3g45) ; [correctif](https://github.com/PrivateBin/PrivateBin/commit/54877bec637cc133ec0a8bf5fd5cf89389ad8fae) et [PR 2106](https://github.com/PrivateBin/PrivateBin/pull/2106) consultés le 26 décembre. L'avis donne 2.0.6 comme début de plage et 2.1.1 comme correction ; la fiche CVE précise la borne supérieure exclue.
- Flux : au moment de la prévisualisation d'une pièce jointe SVG contrôlée par l'auteur, l'assainisseur travaille sur du texte Unicode. Une conversion ultérieure vers un tableau d'octets perd des informations et peut recréer des délimiteurs de balisage, donc une grammaire différente de celle examinée. L'URL du Blob SVG peut servir d'image inerte mais aussi être ouverte comme document par le destinataire.
- Conditions et impact attribués à l'avis : auteur anonyme, interaction du destinataire, document de même origine ; exécution rapportée dans Chromium 154, avec une politique CSP par défaut ne protégeant pas cette navigation comme attendu. Cela ne démontre ni une règle universelle pour les Blob/CSP, ni un accès au secret de déchiffrement ou à d'autres contenus privés.
- Correctif lu : décodage UTF-8 strict avant assainissement, encodage fidèle du texte dans l'URL de prévisualisation, refus de la prévisualisation si le texte n'est pas valide et traitement des octets en tant qu'octets dans le helper générique. Vérifier séparément la politique SVG et l'isolation du contexte final ; une data URL n'est pas une garantie universelle.
- Leçon : rechercher les conversions de chaînes, les constructeurs de Blob, le type MIME et les consommateurs. Ne pas confondre une chaîne binaire déjà bornée à un octet (p. ex. sortie d'atob) avec du texte Unicode. Ne pas conclure sur l'exécution sans connaître le consommateur final, l'origine et les protections applicables.

## CVE-2026-159648 — Huginn : widget de contenu HTML activé par une description

- [Avis éditeur GHSA-8j9x-gppp-695h, 24 décembre 2026](https://github.com/huginn/huginn/security/advisories/GHSA-8j9x-gppp-695h) ; [fiche CVE/GHSA](https://github.com/advisories/GHSA-xxcv-245c-mpch) consultée le 26 décembre. Versions affectées jusqu'à v2026.12.21 selon l'avis ; correction v2026.12.25.
- Flux : la description Markdown assainie d'un scénario peut conserver un élément correspondant à l'activation d'une aide contextuelle ; le widget lit une valeur d'attribut DOM décodée et la rend en HTML lors du survol, d'après la fiche CVE.
- Conditions : auteur authentifié, scénario partagé à un autre compte, widget effectivement activé, contexte de rendu HTML. L'avis rapporte une exécution dans l'origine Huginn. Le correctif restreint l'activation aux contrôles intégrés d'après l'éditeur ; le [commit court indiqué](https://github.com/huginn/huginn/commit/08a4761) n'a pas été récupéré indépendamment et les détails d'implémentation restent inconnus.
- Leçon : tracer les classes/attributs conservés par l'assainisseur, les sélecteurs globaux ou délégués, l'origine des contrôles, le mode HTML/texte effectif, les options par élément et l'éventuel assainissement de second niveau. Un attribut correctement échappé ne suffit pas lorsqu'un composant l'interprète ensuite comme HTML.

## Limites

Synthèses attribuées, pas de reproduction des charges d'exploitation ni d'exécution de navigateur. Les deux mécanismes affinent le raisonnement existant sur la finalité du rendu, sans établir de vulnérabilité dans un dépôt audité. Les versions et constats sont bornés aux sources citées. Les nouveaux [scénarios synthétiques](../../../maintenance/security/xss-final-render-context-scenarios-2026-12-26.md) sont indépendants des applications originales.
