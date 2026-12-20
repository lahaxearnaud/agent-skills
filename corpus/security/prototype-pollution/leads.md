# Pistes et cas adjacents (non comptés)

Consultation 2026-12-20. Ces sources ne contribuent pas au total. Compléter le mécanisme/versions à partir du correctif ou de la source directe avant promotion ; ne pas présenter une piste comme un fait établi sur un projet cible.

- [deepmerge-ts, GHSA-r9w3-g83q-m6hq](https://github.com/advisories/ghsa-r9w3-g83q-m6hq) — description consultée mais détail de cible/portée ou chemin insuffisant pour une fiche robuste : prototype mutation reported; scope not specified in advisory.
- [merge, GHSA-7wpw-2hjm-89gp](https://github.com/advisories/GHSA-7wpw-2hjm-89gp) — description consultée mais détail de cible/portée ou chemin insuffisant pour une fiche robuste : scope not detailed in advisory.
- [utils-extend, GHSA-6pq3-928q-x6w6](https://github.com/advisories/GHSA-6pq3-928q-x6w6) — description consultée mais détail de cible/portée ou chemin insuffisant pour une fiche robuste : shared attributes reported.
- [@ranfdev/deepobj, GHSA-x7q7-fchv-8h2j](https://github.com/advisories/GHSA-x7q7-fchv-8h2j) — description consultée mais détail de cible/portée ou chemin insuffisant pour une fiche robuste : prototype mutation reported, exact object not specified in short advisory.
- [flat, GHSA-2j2x-2gpw-g8fm](https://github.com/advisories/GHSA-2j2x-2gpw-g8fm) — description consultée mais détail de cible/portée ou chemin insuffisant pour une fiche robuste : prototype attributes; exact scope not specified in brief notice.
- [devalue, GHSA-cfw5](https://github.com/advisories/GHSA-cfw5-2vxh-hr84) et [avis apparenté GHSA-mwv9](https://github.com/advisories/GHSA-mwv9-gp5h-frr4) : own property seule n'établit pas une mutation ; examiner consommation ultérieure et dédupliquer avec les rapports liés.
- [Convict](https://github.com/advisories/GHSA-44fc-8fm5-q62h), [set-in](https://github.com/advisories/GHSA-2c4m-g7rx-63q7) et [deephas](https://github.com/advisories/GHSA-2733-6c58-pf27) : les reproductions consultées supposent une modification préalable d'un prototype/méthode de builtin ; ne pas les compter comme contournements directs via entrée seule. Vérifier le contrat réel avant promotion.
- [qs, GHSA-hrpp-h998-j3pp](https://github.com/advisories/GHSA-hrpp-h998-j3pp) : blocage rapporté, portée exacte du prototype insuffisamment établie pour ce corpus ; cas voisin de DoS.
- [querystringify](https://github.com/advisories/GHSA-hxcm-v35h-mg2x) : propriété intégrée écrasée dans le résultat; établir l'identité de la cible avant qualification.
- [vue-template-compiler](https://github.com/advisories/GHSA-g3ch-rx76-35fx) : gadget potentiel à qualifier, pas analysé en détail.

Les pistes ne sont pas utilisées comme base de règles autonomes. La revue statique ne doit ni télécharger des dépendances ni exécuter des PoC.
