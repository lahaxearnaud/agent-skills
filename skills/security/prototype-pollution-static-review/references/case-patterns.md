# Published case patterns (offline)

Original summaries of consulted public reports, 2026-12-20 and 2026-12-28. These are historical examples, not evidence against the target. Version ranges are for the named package; verify exact package/overload/build. No payloads or reproductions retained.

## Lodash merge/defaultsDeep (three related fixes)

[GHSA-fvqr-27wr-82fm](https://github.com/advisories/GHSA-fvqr-27wr-82fm), [related report 1](https://github.com/advisories/GHSA-4xc9-xhrj-v574), [related report 2](https://github.com/advisories/GHSA-jf85-cpcp-j695) — GitHub Reviewed advisory; affected: lodash <4.17.5, <4.17.11, defaultsDeep <4.17.12; fixed: 4.17.5, 4.17.11, 4.17.12; standalone/defaultsdeep 4.6.1 (see package ranges).

Recursive traversal follows inherited prototype; first report uses __proto__, later reports constructor/prototype; defaultsDeep fix needed separately. Scope: shared Object.prototype; inherited values across objects in realm. Reported effect: Primitive reported; consequence depends on application consumption. Control: Upgrade applicable package and enforce own-key target traversal and recursive schema. Application reachability and consumption require local evidence.

## merge-deep

[GHSA-r6rj-9ch6-g264](https://github.com/advisories/GHSA-r6rj-9ch6-g264), [related report 1](https://securitylab.github.com/advisories/GHSL-2020-160-merge-deep/) — GitHub Reviewed advisory; affected: <3.0.3; fixed: 3.0.3.

Partial guard rejects __proto__ but traversal through constructor still reaches Object.prototype; mutation can precede exception. Scope: shared Object.prototype. Reported effect: Primitive persists even if merge throws; auth bypass in report illustrative, not universal. Control: Filter each segment and reject inherited destination; upgrade. Application reachability and consumption require local evidence.

## GraphQL Tools mergeDeep

[GHSA-7mx3-vvmw-hjmv](https://github.com/advisories/GHSA-7mx3-vvmw-hjmv) — GitHub Reviewed advisory; affected: <=12.0.0; fixed: 12.0.1.

Result merge follows inherited objects and mutates Function.prototype method used by later requests. Scope: shared Function.prototype, same process. Reported effect: Advisory reports subsequent requests fail until restart on affected supergraph. Control: Upgrade; own destination lookup and reject unsafe alias traversal. Application reachability and consumption require local evidence.

## defu

[GHSA-737v-mqg7-c878](https://github.com/advisories/GHSA-737v-mqg7-c878) — GitHub Reviewed advisory; affected: <=6.1.4; fixed: 6.1.5.

Internal Object.assign into ordinary object invokes inherited setter; subsequent for-in copies inherited values despite key guard. Scope: temporary target prototype; result gains attacker-controlled fields, not demonstrated global write. Reported effect: Intended defaults overridden; use-dependent impact. Advisory impact wording says first argument while root cause copies defaults; inspect concrete call order. Control: Upgrade; spread for shallow own copy and validate recursive keys/reads. Application reachability and consumption require local evidence.

## Immutable.js

[GHSA-wf6x-7x77-mvgw](https://github.com/immutable-js/immutable-js/security/advisories/GHSA-wf6x-7x77-mvgw) — maintainer advisory; affected: affected through 5.1.4; consult branch ranges; fixed: 3.8.3; 4.3.7; 5.1.5.

Plain-object assignment in merge/conversion creates inherited target properties when special keys copied. Scope: converted/merged object prototype per assignment; do not assume realm-wide scope. Reported effect: Prototype injection and unexpected properties; consumer effect conditional. Control: Upgrade; validate conversion schema and use safe own-definition semantics. Application reachability and consumption require local evidence.

## object-path set and array type bypass

[GHSA-cwx2-736x-mf6w](https://github.com/mariocasciaro/object-path/security/advisories/GHSA-cwx2-736x-mf6w), [related report 1](https://github.com/advisories/GHSA-v39p-96qg-c8rf) — maintainer advisory; affected: <0.11.5; follow-up <0.11.6; fixed: 0.11.5 then 0.11.6.

Inherited traversal; follow-up strict string comparison bypassed by array-form segment coercion. Scope: shared prototype. Reported effect: Primitive under specified mode; default >=0.11.0 not affected by initial report. Control: Upgrade; disallow inherited traversal; validate segment type before coercion. Application reachability and consumption require local evidence.

## object-path del

[GHSA-8v63-cqqc-6r2c](https://github.com/advisories/GHSA-8v63-cqqc-6r2c) — GitHub Reviewed advisory; affected: <0.11.8; fixed: 0.11.8.

Deletion function can reach inherited prototype and delete default properties. Scope: shared Object.prototype. Reported effect: Deletion/alteration of default behavior, not arbitrary chosen-value write. Control: Upgrade; guard delete path and restrict own target. Application reachability and consumption require local evidence.

## Lodash unset/omit and array bypass

[GHSA-xxjr-mmjv-4gpg](https://github.com/lodash/lodash/security/advisories/GHSA-xxjr-mmjv-4gpg), [related report 1](https://github.com/lodash/lodash/security/advisories/GHSA-f23m-r3pf-42rh) — maintainer advisory; affected: lodash >=4.0.0 <4.17.23; follow-up >=4.17.23 <4.18.1; standalone packages <4.18.0; fixed: 4.17.23 initial; 4.18.1 full package follow-up; standalone 4.18.0.

Paths reach shared prototypes for deletion; initial string-only guard misses array-coerced segments. Scope: Object/Number/String prototype members. Reported effect: Deletion only, cannot assign arbitrary replacement value. Control: Upgrade; enforce canonical segment types and own deletion. Application reachability and consumption require local evidence.

## Immer applyPatches and array bypass

[GHSA-9qmh-276g-x5pj](https://github.com/advisories/GHSA-9qmh-276g-x5pj), [related report 1](https://github.com/advisories/GHSA-33f9-j839-rf8h) — GitHub Reviewed advisory; affected: >=7.0.0 <8.0.1 initial; >=7.0.0 <9.0.6 follow-up; fixed: 8.0.1 initial; 9.0.6 follow-up.

applyPatches traverses prototype keys; initial comparison with strings misses array-form segments coerced to property keys. Scope: shared Object.prototype. Reported effect: Primitive reported; patch data not safe merely because Immer is immutable. Control: Upgrade; reject noncanonical segments and validate patch operations. Application reachability and consumption require local evidence.

## Vue I18n locale key operations

[GHSA-mp7h-j8pr-w35w](https://github.com/advisories/GHSA-mp7h-j8pr-w35w) — GitHub Reviewed advisory; affected: vue-i18n >=7.0.0 <=11.4.13; 12.0.0-alpha.1–alpha.4; core package ranges differ; fixed: 11.4.14; 12.0.0-alpha.5; bridge no fix listed.

Inherited container lookup selects Object.prototype, global Object or built-in functions for merge; set methods may instead replace container prototype. Scope: shared built-ins or local/shared config object depending on method; browser and SSR. Reported effect: Pollution or unexpected translations/formatting; no blanket XSS/RCE. Control: Upgrade; validate locale IDs and own lookup for containers. Application reachability and consumption require local evidence.

## qs protection bypass

[GHSA-gqgv-6jq5-jjj9](https://github.com/advisories/GHSA-gqgv-6jq5-jjj9) — GitHub Reviewed advisory; affected: <6.0.4; 6.1.x <6.1.2; 6.2.x <6.2.3; 6.3.x <6.3.2; fixed: 6.0.4; 6.1.2; 6.2.3; 6.3.2.

Bracket syntax allows bypass of prior protection; prototype alteration reported. Scope: advisory reports Object prototype; exact target depends on parse path. Reported effect: Potential DoS/code execution in specific circumstances, no gadget shown. Control: Upgrade and validate decoded keys, not raw bracket syntax. Application reachability and consumption require local evidence.

## flatted

[GHSA-rf6f-7fwh-wjgh](https://github.com/WebReflection/flatted/security/advisories/GHSA-rf6f-7fwh-wjgh) — maintainer advisory; affected: <=3.4.1; fixed: 3.4.2.

Resolver accepts arbitrary string as array index; inherited getter yields live Array.prototype reference assigned to output. Scope: escaped live Array.prototype reference; later consumer write required. Reported effect: Indirection primitive, not direct global mutation by parser alone. Control: Upgrade; require valid own numeric indices and reject unexpected references. Application reachability and consumption require local evidence.

## AdonisJS bodyparser initial + incomplete fix

[GHSA-f5x2-vj4h-vg4c](https://github.com/advisories/GHSA-f5x2-vj4h-vg4c), [related report 1](https://github.com/advisories/GHSA-qcm7-3vpr-hj5h) — GitHub Reviewed advisory; affected: <=10.1.2; 11.0.0-next.0–next.8 initial; 10.1.3–10.1.4 and 11.0.0-next.9–11.0.1 follow-up; fixed: 10.1.3/11.0.0-next.9 initial; 10.1.5/11.0.3 full follow-up.

Initial unsafe field assignment; follow-up null-prototype root not sufficient because helper constructs ordinary nested objects. Scope: shared Object.prototype in server process. Reported effect: Remote primitive documented; auth bypass/RCE conditional on gadgets. Control: Upgrade full fix; validate every segment/allocate safe nested targets. Application reachability and consumption require local evidence.

## devalue

[GHSA-vj54-72f3-p5jv](https://github.com/advisories/GHSA-vj54-72f3-p5jv) — GitHub Reviewed advisory; affected: <5.3.2; fixed: 5.3.2.

Deserializer assigns prototype-bearing property to resulting object. Scope: per-result instance. Reported effect: Inherited fields can alter validations; not evidence of shared Object.prototype mutation. Control: Upgrade; define own fields and validate object when consumed. Application reachability and consumption require local evidence.

## JSON5

[GHSA-9c47-m6qq-7p4h](https://github.com/json5/json5/security/advisories/GHSA-9c47-m6qq-7p4h) — maintainer advisory; affected: 2.0.0–<2.2.2; <1.0.2; fixed: 2.2.2; 1.0.2.

Parser assigns prototype-related key using unsafe assignment semantics. Scope: result object only; explicitly not global. Reported effect: Potential logic bypass, depending on how caller consumes object. Control: Upgrade; own field access and schema validation. Application reachability and consumption require local evidence.

## tough-cookie

[GHSA-72xf-g2v4-qvf3](https://github.com/advisories/GHSA-72xf-g2v4-qvf3) — GitHub Reviewed advisory; affected: <4.1.3; fixed: 4.1.3.

Cookie store initialization uses unsafe objects indexed by cookie-controlled values. Scope: prototype pollution reported under nondefault mode. Reported effect: Scope/impact depends on store and mode; not ordinary default cookie handling. Control: Upgrade and avoid unsafe mode; use safe dictionaries. Application reachability and consumption require local evidence.

## js-cookie

[GHSA-qjx8-664m-686j](https://github.com/advisories/GHSA-qjx8-664m-686j) — GitHub Reviewed advisory; affected: <=3.0.5; fixed: 3.0.7.

assign changes merged attrs object's prototype; downstream for-in serializes inherited attrs. Scope: per-instance, Object.prototype untouched. Reported effect: Unexpected cookie attributes; real cookie scope/flags depend on browser rules. Control: Upgrade; allowlist cookie attributes, own-copy and own enumeration. Application reachability and consumption require local evidence.

## Handlebars runtime partial resolution

[GHSA-2qvq-rjwj-gvw9](https://github.com/advisories/GHSA-2qvq-rjwj-gvw9) — GitHub Reviewed advisory; affected: 4.0.0–<4.7.9; fixed: 4.7.9.

Plain lookup on options.partials accepts inherited body, warning does not stop rendering. Scope: existing shared pollution consumed. Reported effect: Unescaped partial output may lead to XSS when rendered; no independent source. Control: Upgrade and require own partial lookup; fix writer separately. Application reachability and consumption require local evidence.

## Axios HTTP adapter read-side

[GHSA-q8qp-cvcw-x6jj](https://github.com/axios/axios/security/advisories/GHSA-q8qp-cvcw-x6jj) — maintainer advisory; affected: >=1.0.0 (metadata; upgrade threshold); fixed: >=1.15.2.

Direct config property reads accept inherited options; selective own helper did not cover all reads. Scope: existing shared pollution consumed. Reported effect: Request/credential/options integrity effects reported; callback injection needs callable value, not generic JSON. Control: Upgrade; build own validated config, remove writer. Application reachability and consumption require local evidence.

## DOMPurify USE_PROFILES

[GHSA-cj63-jhhr-wcxv](https://github.com/advisories/GHSA-cj63-jhhr-wcxv) — GitHub Reviewed advisory; affected: <=3.3.1; fixed: 3.3.2.

Allowlist is recreated as an array; inherited property is treated as allowed attribute. Scope: existing Array.prototype pollution consumed. Reported effect: Sanitizer bypass and XSS shown conditionally; not independent writer. Control: Upgrade; validate own allowlist members, remove pollution source. Application reachability and consumption require local evidence.

## protobufjs generated code gadget

[GHSA-75px-5xx7-5xc7](https://github.com/protobufjs/protobuf.js/security/advisories/GHSA-75px-5xx7-5xc7) — maintainer advisory; affected: <=7.5.5; 8.0.0–8.0.1; fixed: 7.5.6; 8.0.2.

Inherited type-table entry influences generated code. Scope: existing shared pollution consumed. Reported effect: Arbitrary execution reported given prior primitive, property and generation conditions; not standalone. Control: Upgrade; fix primitive and use own/null tables. Application reachability and consumption require local evidence.

## Vue I18n optimized AST consumption

[GHSA-9r9m-ffp6-9x4v](https://github.com/intlify/vue-i18n/security/advisories/GHSA-9r9m-ffp6-9x4v) — maintainer advisory; affected: 9.3.0–10.0.4; package ranges differ; fixed: 9.14.2; 10.0.5.

Optimized message AST property resolved via polluted prototype and rendered unsafely in report. Scope: prior shared pollution consumed. Reported effect: Vendor reports XSS; dependency alone insufficient, normal precompiled AST may contain own field. Control: Upgrade; validate trusted AST and prevent upstream pollution. Application reachability and consumption require local evidence.

## ApostropheCMS browser query parse

[GHSA-m2m5-rw3w-cwmj](https://github.com/advisories/ghsa-m2m5-rw3w-cwmj) — GitHub Reviewed advisory; affected: 4.x before 4.33.0 (metadata <4.33.0); fixed: 4.33.0.

Nested parseQuery descends inherited objects; Vue element property enumeration consumes inherited property. Scope: shared Object.prototype in victim browser realm. Reported effect: Advisory reports source-to-DOM XSS chain in authenticated UI, separate from server-side case. Control: Upgrade and sanitize parser before nested writes. Application reachability and consumption require local evidence.

## Faye Node server

[GHSA-jjw8-39g8-f727](https://github.com/faye/faye/security/advisories/GHSA-jjw8-39g8-f727) — maintainer advisory; affected: 0.8.0–1.4.1; fixed: 1.4.2.

Plain objects used for dynamic keys; vendor reports inherited connection reference in process. Scope: shared realm, circular references. Reported effect: In-memory engine crashes on publish; possible message theft with other engines/transport; exact trigger withheld by maintainer. Control: Upgrade, safe dictionary keys, inspect engine and containment. Application reachability and consumption require local evidence.

## Nodemailer restriction materialization

- [GHSA-cmwp-c7pw-77gh](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-cmwp-c7pw-77gh) (maintainer advisory, 2026-12-25; consulted 2026-12-28): affected <=11.0.0, fixed 11.0.1. The described message-option merge tests inherited membership before copying forced options and before restoring defaults. Under separate prior prototype pollution an absent own setting can become an own weaker restriction, overriding message/default policy (file/URL attachment access, recipient limit). Own trusted transport restrictions shadow the inherited setting; the direct MailComposer path is not implicated by this particular merge. Reporter tested 10.6.8 and discusses related releases; do not assume all versions were dynamically tested.
- [GHSA-hx48-g5f7-gf47](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-hx48-g5f7-gf47) (maintainer advisory, 2026-12-26; consulted 2026-12-28): affected >=3.0.0 through 11.3.0, fixed 11.3.1. Report by Rizwan Bedekar describes a different earlier stage: parsing trusted connection URL options checks membership in an ordinary object even though prototype mutation keys are filtered. A pre-existing inherited property can suppress creation of its explicit trusted own value. The report tested four releases from 11.0.0 through 11.3.0 and read selected other 11.x versions; versions before 11.0.0 were not tested. Actual versions and option forms matter. Own typed configuration avoids this specific parser path.
- These are related consumer-stage reports (forced overwrite versus omitted materialization), not two independent prototype writes. The advisories and their described code were consulted; patch behavior and reported outcomes were not executed. See [transferable review rules](consumers.md#restriction-materialization-and-precedence).
