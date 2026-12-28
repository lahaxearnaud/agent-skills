# Corpus de prototype pollution JavaScript

Snapshot initial au 2026-12-20, mis à jour au 2026-12-28 : **57 cas documentés** (40 GitHub Reviewed advisory, 17 maintainer advisory). Un enregistrement est un mécanisme/surface publié, pas nécessairement une cause racine indépendante. Avis initiaux et correctifs incomplets de lodash, object-path, Immer, minimist et Adonis sont regroupés lorsqu'ils décrivent la même famille/opération. Les identifiants sont stables et non contigus après exclusion des pistes moins précises. Les sept gadgets sont comptés comme rapports de consommateurs, pas comme cinq primitives de pollution autonomes ; les cas d'instance, de suppression et de référence échappée ne sont pas assimilés à une pollution globale.

| Famille | Cas | Fiches |
|---|---:|---|
| merge | 10 | [Fiches](cases/merge.md) |
| application | 4 | [Fiches](cases/application.md) |
| instance | 8 | [Fiches](cases/instance.md) |
| path | 12 | [Fiches](cases/path.md) |
| deletion | 2 | [Fiches](cases/deletion.md) |
| dictionary | 3 | [Fiches](cases/dictionary.md) |
| parse | 10 | [Fiches](cases/parse.md) |
| reference | 1 | [Fiches](cases/reference.md) |
| gadget | 7 | [Fiches](cases/gadget.md) |

- [Données structurées](cases.json) : identifiant, source exacte, date de publication et consultation, technologie, versions affectées/corrigées, conditions, mécanisme, portée, effet attribué, contrôle, preuve et limites.
- [Pistes et cas voisins exclus](leads.md) : avis trop brefs, ambiguïtés de portée, préconditions de pollution antérieure.
- [Skill autonome](../../../skills/security/prototype-pollution-static-review/SKILL.md) ; [mise à jour](../../../maintenance/security/prototype-pollution-static-review/update-prompt.md) ; [scénarios synthétiques](../../../maintenance/security/prototype-pollution-static-review/evaluation-scenarios.md) ; [évaluation](../../../maintenance/security/prototype-pollution-static-review/evaluation.md).

Les rapports publics sont consultés et résumés, non reproduits. Pour chaque cas, les affirmations de version, mécanisme et impact sont attribuées; une primitive de bibliothèque ne prouve pas sa joignabilité réseau dans une application. Les avis peuvent omettre la portée, la version de runtime, les contraintes d'un consommateur ou l'ordre exact des opérations. Le corpus contient des bibliothèques Web/Node et Vue ; Flutter Web est couvert par la sémantique de la frontière JS et non par un prétendu incident Flutter natif. Aucun payload, secret, code tiers complet, test dynamique ou mesure d'exploitation n'est conservé. Voir [provenance](../../../PROVENANCE.md).

## Index par cas

| ID | Technologie | Source | Portée (rapportée ou limitée) |
|---|---|---|---|
| PP-001 | Lodash merge/defaultsDeep (three related fixes) | [GHSA-fvqr-27wr-82fm](https://github.com/advisories/GHSA-fvqr-27wr-82fm) | shared Object.prototype; inherited values across objects in realm |
| PP-002 | merge-deep | [GHSA-r6rj-9ch6-g264](https://github.com/advisories/GHSA-r6rj-9ch6-g264) | shared Object.prototype |
| PP-003 | hoek | [GHSA-jp4x-w63m-7wgm](https://github.com/advisories/GHSA-jp4x-w63m-7wgm) | shared Object.prototype |
| PP-006 | GraphQL Tools mergeDeep | [GHSA-7mx3-vvmw-hjmv](https://github.com/advisories/GHSA-7mx3-vvmw-hjmv) | shared Function.prototype, same process |
| PP-007 | @phun-ky/defaults-deep | [GHSA-mj3g-7xcc-x4vh](https://github.com/advisories/GHSA-mj3g-7xcc-x4vh) | shared Object.prototype |
| PP-008 | defu | [GHSA-737v-mqg7-c878](https://github.com/advisories/GHSA-737v-mqg7-c878) | temporary target prototype; result gains attacker-controlled fields, not demonstrated global write |
| PP-009 | @nevware21/ts-utils | [GHSA-x7j8-49r8-mr43](https://github.com/advisories/GHSA-x7j8-49r8-mr43) | target prototype explicitly shown; global scope not independently established by description |
| PP-010 | @feathersjs/commons | [GHSA-28xv-ph75-77wh](https://github.com/feathersjs/feathers/security/advisories/GHSA-28xv-ph75-77wh) | shared Object.prototype |
| PP-011 | rangy | [GHSA-65rp-mhqf-8gj3](https://github.com/advisories/GHSA-65rp-mhqf-8gj3) | shared Object.prototype |
| PP-012 | mockjs | [GHSA-mh8j-9jvh-gjf6](https://github.com/advisories/GHSA-mh8j-9jvh-gjf6) | shared object prototype |
| PP-013 | Quasar | [GHSA-3r53-75j5-3g7j](https://github.com/quasarframework/quasar/security/advisories/GHSA-3r53-75j5-3g7j) | shared Object.prototype |
| PP-014 | Immutable.js | [GHSA-wf6x-7x77-mvgw](https://github.com/immutable-js/immutable-js/security/advisories/GHSA-wf6x-7x77-mvgw) | converted/merged object prototype per assignment; do not assume realm-wide scope |
| PP-015 | joi | [GHSA-6w3j-5fw6-r9vr](https://github.com/advisories/ghsa-6w3j-5fw6-r9vr) | shared prototypes or Object function |
| PP-016 | jQuery | [GHSA-6c3j-c64m-qhgq](https://github.com/advisories/GHSA-6c3j-c64m-qhgq) | shared Object.prototype |
| PP-018 | Vuetify | [GHSA-3jp5-5f8r-q2wg](https://github.com/advisories/GHSA-3jp5-5f8r-q2wg) | shared realm; SSR may affect server process |
| PP-019 | Lodash path writers | [GHSA-p6mc-m468-83gw](https://github.com/advisories/GHSA-p6mc-m468-83gw) | shared Object.prototype |
| PP-020 | set-value | [GHSA-4g88-fppr-53pp](https://github.com/advisories/GHSA-4g88-fppr-53pp) | shared Object.prototype |
| PP-021 | object-path set and array type bypass | [GHSA-cwx2-736x-mf6w](https://github.com/mariocasciaro/object-path/security/advisories/GHSA-cwx2-736x-mf6w) | shared prototype |
| PP-022 | object-path del | [GHSA-8v63-cqqc-6r2c](https://github.com/advisories/GHSA-8v63-cqqc-6r2c) | shared Object.prototype |
| PP-023 | hoolock | [GHSA-4c2g-hx49-7h25](https://github.com/advisories/GHSA-4c2g-hx49-7h25) | object prototypes; getter alone is access, not write |
| PP-024 | Dexie | [GHSA-3xgx-r9j4-qw9w](https://github.com/advisories/GHSA-3xgx-r9j4-qw9w) | shared Object.prototype |
| PP-026 | Lodash unset/omit and array bypass | [GHSA-xxjr-mmjv-4gpg](https://github.com/lodash/lodash/security/advisories/GHSA-xxjr-mmjv-4gpg) | Object/Number/String prototype members |
| PP-028 | dset | [GHSA-f6v4-cf5j-vf3w](https://github.com/advisories/GHSA-f6v4-cf5j-vf3w) | shared objects (advisory) |
| PP-029 | Immer applyPatches and array bypass | [GHSA-9qmh-276g-x5pj](https://github.com/advisories/GHSA-9qmh-276g-x5pj) | shared Object.prototype |
| PP-030 | LangSmith JS SDK | [GHSA-fw9q-39r9-c252](https://github.com/advisories/GHSA-fw9q-39r9-c252) | shared Object.prototype in Node |
| PP-031 | Mongoose | [GHSA-664h-wqgq-64gw](https://github.com/advisories/GHSA-664h-wqgq-64gw) | shared Object.prototype (specific metadata keys, not arbitrary value contract) |
| PP-032 | flat-to-nested | [GHSA-hp36-v28f-w3r4](https://github.com/advisories/GHSA-hp36-v28f-w3r4) | shared Object.prototype |
| PP-033 | Vue I18n locale key operations | [GHSA-mp7h-j8pr-w35w](https://github.com/advisories/GHSA-mp7h-j8pr-w35w) | shared built-ins or local/shared config object depending on method; browser and SSR |
| PP-034 | Vue I18n handleFlatJson | [GHSA-p2ph-7g93-hw3m](https://github.com/intlify/vue-i18n/security/advisories/GHSA-p2ph-7g93-hw3m) | shared Object.prototype |
| PP-035 | gettext-converter | [GHSA-f4jp-rw7w-ccwg](https://github.com/advisories/GHSA-f4jp-rw7w-ccwg) | prototype pollution reported |
| PP-036 | minimist (initial + follow-up) | [GHSA-vh95-rmgr-6w4m](https://github.com/advisories/GHSA-vh95-rmgr-6w4m) | shared Object.prototype |
| PP-037 | yargs-parser | [GHSA-p9pc-299p-vxgp](https://github.com/advisories/GHSA-p9pc-299p-vxgp) | shared Object.prototype |
| PP-038 | qs protection bypass | [GHSA-gqgv-6jq5-jjj9](https://github.com/advisories/GHSA-gqgv-6jq5-jjj9) | advisory reports Object prototype; exact target depends on parse path |
| PP-039 | flatted | [GHSA-rf6f-7fwh-wjgh](https://github.com/WebReflection/flatted/security/advisories/GHSA-rf6f-7fwh-wjgh) | escaped live Array.prototype reference; later consumer write required |
| PP-040 | AdonisJS bodyparser initial + incomplete fix | [GHSA-f5x2-vj4h-vg4c](https://github.com/advisories/GHSA-f5x2-vj4h-vg4c) | shared Object.prototype in server process |
| PP-041 | parse-nested-form-data | [GHSA-xp7r-j8r6-j9h3](https://github.com/advisories/GHSA-xp7r-j8r6-j9h3) | shared Object.prototype; array-digit path not demonstrated vulnerable |
| PP-042 | Conform | [GHSA-624g-8qjg-8qxf](https://github.com/edmundhung/conform/security/advisories/GHSA-624g-8qjg-8qxf) | shared prototype mutation reported |
| PP-043 | Qwik City | [GHSA-xqg6-98cw-gxhq](https://github.com/QwikDev/qwik/security/advisories/GHSA-xqg6-98cw-gxhq) | shared Object.prototype |
| PP-044 | @rvf/set-get | [GHSA-c567-44rc-m5hq](https://github.com/advisories/GHSA-c567-44rc-m5hq) | shared Object.prototype |
| PP-045 | @orpc/client | [GHSA-m272-9rp6-32mc](https://github.com/advisories/GHSA-m272-9rp6-32mc) | shared Object.prototype |
| PP-046 | devalue | [GHSA-vj54-72f3-p5jv](https://github.com/advisories/GHSA-vj54-72f3-p5jv) | per-result instance |
| PP-047 | JSON5 | [GHSA-9c47-m6qq-7p4h](https://github.com/json5/json5/security/advisories/GHSA-9c47-m6qq-7p4h) | result object only; explicitly not global |
| PP-048 | ini | [GHSA-qqgx-2p2h-9c37](https://github.com/advisories/GHSA-qqgx-2p2h-9c37) | application prototype pollution per notice |
| PP-049 | protobufjs option setter | [GHSA-h755-8qp9-cq85](https://github.com/advisories/GHSA-h755-8qp9-cq85) | shared Object.prototype |
| PP-050 | js-yaml | [GHSA-mh29-5h37-fv8m](https://github.com/nodeca/js-yaml/security/advisories/GHSA-mh29-5h37-fv8m) | returned object prototype |
| PP-051 | tough-cookie | [GHSA-72xf-g2v4-qvf3](https://github.com/advisories/GHSA-72xf-g2v4-qvf3) | prototype pollution reported under nondefault mode |
| PP-052 | js-cookie | [GHSA-qjx8-664m-686j](https://github.com/advisories/GHSA-qjx8-664m-686j) | per-instance, Object.prototype untouched |
| PP-053 | protobufjs generated message constructors | [GHSA-fx83-v9x8-x52w](https://github.com/advisories/GHSA-fx83-v9x8-x52w) | message instance only |
| PP-054 | Handlebars runtime partial resolution | [GHSA-2qvq-rjwj-gvw9](https://github.com/advisories/GHSA-2qvq-rjwj-gvw9) | existing shared pollution consumed |
| PP-055 | Axios HTTP adapter read-side | [GHSA-q8qp-cvcw-x6jj](https://github.com/axios/axios/security/advisories/GHSA-q8qp-cvcw-x6jj) | existing shared pollution consumed |
| PP-056 | DOMPurify USE_PROFILES | [GHSA-cj63-jhhr-wcxv](https://github.com/advisories/GHSA-cj63-jhhr-wcxv) | existing Array.prototype pollution consumed |
| PP-057 | protobufjs generated code gadget | [GHSA-75px-5xx7-5xc7](https://github.com/protobufjs/protobuf.js/security/advisories/GHSA-75px-5xx7-5xc7) | existing shared pollution consumed |
| PP-058 | Vue I18n optimized AST consumption | [GHSA-9r9m-ffp6-9x4v](https://github.com/intlify/vue-i18n/security/advisories/GHSA-9r9m-ffp6-9x4v) | prior shared pollution consumed |
| PP-059 | ApostropheCMS browser query parse | [GHSA-m2m5-rw3w-cwmj](https://github.com/advisories/ghsa-m2m5-rw3w-cwmj) | shared Object.prototype in victim browser realm |
| PP-060 | Faye Node server | [GHSA-jjw8-39g8-f727](https://github.com/faye/faye/security/advisories/GHSA-jjw8-39g8-f727) | shared realm, circular references |
| PP-061 | Nodemailer forced message restriction merge | [GHSA-cmwp-c7pw-77gh](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-cmwp-c7pw-77gh) | existing shared pollution consumed; inherited value becomes own option |
| PP-062 | Nodemailer connection URL restriction parser | [GHSA-hx48-g5f7-gf47](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-hx48-g5f7-gf47) | existing shared pollution consumed at separate configuration construction stage |

Les deux avis Nodemailer ajoutés le 2026-12-28 concernent deux étapes de consommation d'une pollution préalable, pas deux nouvelles primitives. Voir les [scénarios synthétiques](../../../maintenance/security/daily-review-2026-12-28-scenarios.md).
