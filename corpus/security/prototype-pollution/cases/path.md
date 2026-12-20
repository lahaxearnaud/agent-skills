# path — 12 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-019 — Lodash path writers

- Source: [GHSA-p6mc-m468-83gw](https://github.com/advisories/GHSA-p6mc-m468-83gw) (GitHub Reviewed advisory; published Jul 15, 2020; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: lodash >=3.7.0 <4.17.19; standalone pick/set/setWith/update/updateWith ranges per notice. Fixed: lodash 4.17.19; lodash-es 4.17.20; affected standalone packages no fix listed.
- Actor/input: user-supplied property identifiers or arrays to pick/set/update/zipObjectDeep variants
- Mechanism: Path traversal can walk into Object.prototype and write there.
- Scope: shared Object.prototype
- Attributed effect: Primitive; DoS/code execution conditional.
- Control: Upgrade full package; validated, normalized segments and own traversal.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-020 — set-value

- Source: [GHSA-4g88-fppr-53pp](https://github.com/advisories/GHSA-4g88-fppr-53pp) (GitHub Reviewed advisory; published Aug 27, 2019; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <2.0.1; 3.0.0. Fixed: 2.0.1; 3.0.1.
- Actor/input: controlled path to set
- Mechanism: Setter fails to validate which object properties are updated.
- Scope: shared Object.prototype
- Attributed effect: Addition/modification of shared properties.
- Control: Upgrade; validate every segment and resolve own target only.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-021 — object-path set and array type bypass

- Source: [GHSA-cwx2-736x-mf6w](https://github.com/mariocasciaro/object-path/security/advisories/GHSA-cwx2-736x-mf6w) (maintainer advisory; published Oct 19, 2020; consulted 2026-12-20). [Related report 1](https://github.com/advisories/GHSA-v39p-96qg-c8rf). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <0.11.5; follow-up <0.11.6. Fixed: 0.11.5 then 0.11.6.
- Actor/input: controlled path in set; includeInheritedProps enabled for >=0.11.0
- Mechanism: Inherited traversal; follow-up strict string comparison bypassed by array-form segment coercion.
- Scope: shared prototype
- Attributed effect: Primitive under specified mode; default >=0.11.0 not affected by initial report.
- Control: Upgrade; disallow inherited traversal; validate segment type before coercion.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-023 — hoolock

- Source: [GHSA-4c2g-hx49-7h25](https://github.com/advisories/GHSA-4c2g-hx49-7h25) (GitHub Reviewed advisory; published Jan 23, 2024; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: >=2.0.0 <2.2.1. Fixed: 2.2.1.
- Actor/input: controlled path into get/set/update
- Mechanism: Path utilities permit inherited prototype access or alteration.
- Scope: object prototypes; getter alone is access, not write
- Attributed effect: Unsafe access/mutation; effect depends on operation and consumer.
- Control: Upgrade; throws on inherited access; verify path validation.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-024 — Dexie

- Source: [GHSA-3xgx-r9j4-qw9w](https://github.com/advisories/GHSA-3xgx-r9j4-qw9w) (GitHub Reviewed advisory; published May 3, 2022; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <3.2.2; 4.0.0-alpha.1–alpha.2. Fixed: 3.2.2; 4.0.0-alpha.3.
- Actor/input: untrusted key path in setByKeyPath / collection modifications
- Mechanism: Dynamic key path does not reject proto or constructor navigation.
- Scope: shared Object.prototype
- Attributed effect: Adds/modifies prototype data; browser app impact conditional.
- Control: Upgrade; constrain key paths.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-028 — dset

- Source: [GHSA-f6v4-cf5j-vf3w](https://github.com/advisories/GHSA-f6v4-cf5j-vf3w) (GitHub Reviewed advisory; published Sep 11, 2024; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <3.1.4. Fixed: 3.1.4.
- Actor/input: untrusted setter path
- Mechanism: Improper sanitization of prototype-related path lets recursive assignments reach prototype.
- Scope: shared objects (advisory)
- Attributed effect: Prototype write; concrete gadget unknown.
- Control: Upgrade; normalize segment type then validate.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-029 — Immer applyPatches and array bypass

- Source: [GHSA-9qmh-276g-x5pj](https://github.com/advisories/GHSA-9qmh-276g-x5pj) (GitHub Reviewed advisory; published Jan 20, 2021; consulted 2026-12-20). [Related report 1](https://github.com/advisories/GHSA-33f9-j839-rf8h). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: >=7.0.0 <8.0.1 initial; >=7.0.0 <9.0.6 follow-up. Fixed: 8.0.1 initial; 9.0.6 follow-up.
- Actor/input: untrusted patch paths and values
- Mechanism: applyPatches traverses prototype keys; initial comparison with strings misses array-form segments coerced to property keys.
- Scope: shared Object.prototype
- Attributed effect: Primitive reported; patch data not safe merely because Immer is immutable.
- Control: Upgrade; reject noncanonical segments and validate patch operations.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-030 — LangSmith JS SDK

- Source: [GHSA-fw9q-39r9-c252](https://github.com/advisories/GHSA-fw9q-39r9-c252) (GitHub Reviewed advisory; published Apr 9, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=0.5.17. Fixed: 0.5.18.
- Actor/input: keys in data processed by createAnonymizer
- Mechanism: Vendored lodash set variant blocks only __proto__ at assignment but permits constructor/prototype traversal.
- Scope: shared Object.prototype in Node
- Attributed effect: Library primitive; no evidence ordinary Python SDK affected.
- Control: Upgrade SDK; validate normalized paths and review vendored code.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-031 — Mongoose

- Source: [GHSA-664h-wqgq-64gw](https://github.com/advisories/GHSA-664h-wqgq-64gw) (GitHub Reviewed advisory; published Jul 20, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <6.13.10; 7.x <7.8.10; 8.x <8.24.1; 9.x <9.7.2. Fixed: 6.13.10; 7.8.10; 8.24.1; 9.7.2.
- Actor/input: user-controlled update object in update casting
- Mechanism: Prototype-prefixed dotted path reaches schema lookup and writes metadata to Object.prototype.
- Scope: shared Object.prototype (specific metadata keys, not arbitrary value contract)
- Attributed effect: Prototype mutation; do not infer general RCE.
- Control: Upgrade and allowlist fields before update, including nested own keys.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-034 — Vue I18n handleFlatJson

- Source: [GHSA-p2ph-7g93-hw3m](https://github.com/intlify/vue-i18n/security/advisories/GHSA-p2ph-7g93-hw3m) (maintainer advisory; published Mar 7, 2025; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: vue-i18n >=9.1 <=11.1.1; intlify packages as notice. Fixed: 9.14.3; 10.0.6; 11.1.2; 9.1.11 for legacy packages.
- Actor/input: flat translation keys to handleFlatJson
- Mechanism: Flat-key expansion can follow prototype setter during nested writes.
- Scope: shared Object.prototype
- Attributed effect: Global prototype write; further injection depends on downstream integration.
- Control: Upgrade and validate translation source/segments.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-035 — gettext-converter

- Source: [GHSA-f4jp-rw7w-ccwg](https://github.com/advisories/GHSA-f4jp-rw7w-ccwg) (GitHub Reviewed advisory; published Jun 12, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <1.3.3. Fixed: 1.3.3.
- Actor/input: untrusted translation keys to js2i18next
- Mechanism: Separator-delimited segments become dynamic nested keys; missing prototype segment rejection.
- Scope: prototype pollution reported
- Attributed effect: DoS or further effects conditional.
- Control: Reject prototype-related segments before assignment.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-049 — protobufjs option setter

- Source: [GHSA-h755-8qp9-cq85](https://github.com/advisories/GHSA-h755-8qp9-cq85) (GitHub Reviewed advisory; published Jul 5, 2023; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 6.10.0–<6.11.4; 7.0.0–<7.2.5. Fixed: 6.11.4; 7.2.5.
- Actor/input: untrusted .proto descriptors/options, parse/load or setProperty
- Mechanism: Constructor/prototype path in option assignment reaches shared prototype; distinct earlier __proto__ report not counted.
- Scope: shared Object.prototype
- Attributed effect: Primitive reported; no RCE from normal trusted binary decode.
- Control: Upgrade; trusted schema/provenance and safe traversal.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
