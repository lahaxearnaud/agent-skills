# instance — 8 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-008 — defu

- Source: [GHSA-737v-mqg7-c878](https://github.com/advisories/GHSA-737v-mqg7-c878) (GitHub Reviewed advisory; published Apr 2, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=6.1.4. Fixed: 6.1.5.
- Actor/input: untrusted JSON/config passed to affected defaults merge
- Mechanism: Internal Object.assign into ordinary object invokes inherited setter; subsequent for-in copies inherited values despite key guard.
- Scope: temporary target prototype; result gains attacker-controlled fields, not demonstrated global write
- Attributed effect: Intended defaults overridden; use-dependent impact. Advisory impact wording says first argument while root cause copies defaults; inspect concrete call order.
- Control: Upgrade; spread for shallow own copy and validate recursive keys/reads.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-009 — @nevware21/ts-utils

- Source: [GHSA-x7j8-49r8-mr43](https://github.com/advisories/GHSA-x7j8-49r8-mr43) (GitHub Reviewed advisory; published May 19, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=0.13.0. Fixed: 0.14.0.
- Actor/input: untrusted object to objDeepCopy/objCopyProps
- Mechanism: _copyProps for-in includes inherited enumerable properties; ordinary assignment of own __proto__ changes target prototype.
- Scope: target prototype explicitly shown; global scope not independently established by description
- Attributed effect: Unexpected inherited data or altered target behavior; downstream effect conditional.
- Control: Own-property iteration and filter dangerous keys; upgrade.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-014 — Immutable.js

- Source: [GHSA-wf6x-7x77-mvgw](https://github.com/immutable-js/immutable-js/security/advisories/GHSA-wf6x-7x77-mvgw) (maintainer advisory; published Mar 3, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: affected through 5.1.4; consult branch ranges. Fixed: 3.8.3; 4.3.7; 5.1.5.
- Actor/input: untrusted merge or Map key then toObject/toJS
- Mechanism: Plain-object assignment in merge/conversion creates inherited target properties when special keys copied.
- Scope: converted/merged object prototype per assignment; do not assume realm-wide scope
- Attributed effect: Prototype injection and unexpected properties; consumer effect conditional.
- Control: Upgrade; validate conversion schema and use safe own-definition semantics.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-046 — devalue

- Source: [GHSA-vj54-72f3-p5jv](https://github.com/advisories/GHSA-vj54-72f3-p5jv) (GitHub Reviewed advisory; published Aug 26, 2025; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <5.3.2. Fixed: 5.3.2.
- Actor/input: untrusted devalue serialized text
- Mechanism: Deserializer assigns prototype-bearing property to resulting object.
- Scope: per-result instance
- Attributed effect: Inherited fields can alter validations; not evidence of shared Object.prototype mutation.
- Control: Upgrade; define own fields and validate object when consumed.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-047 — JSON5

- Source: [GHSA-9c47-m6qq-7p4h](https://github.com/json5/json5/security/advisories/GHSA-9c47-m6qq-7p4h) (maintainer advisory; published Dec 23, 2022; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 2.0.0–<2.2.2; <1.0.2. Fixed: 2.2.2; 1.0.2.
- Actor/input: untrusted text to JSON5.parse
- Mechanism: Parser assigns prototype-related key using unsafe assignment semantics.
- Scope: result object only; explicitly not global
- Attributed effect: Potential logic bypass, depending on how caller consumes object.
- Control: Upgrade; own field access and schema validation.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-050 — js-yaml

- Source: [GHSA-mh29-5h37-fv8m](https://github.com/nodeca/js-yaml/security/advisories/GHSA-mh29-5h37-fv8m) (maintainer advisory; published Nov 12, 2025; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 4.0.0–<4.1.1; <3.14.2. Fixed: 4.1.1; 3.14.2.
- Actor/input: untrusted YAML containing merges
- Mechanism: Merge assignment can change the parsed result's prototype.
- Scope: returned object prototype
- Attributed effect: Inherited data alteration; no shared global claim.
- Control: Upgrade; validate parsed config, hardening flag additional only.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-052 — js-cookie

- Source: [GHSA-qjx8-664m-686j](https://github.com/advisories/GHSA-qjx8-664m-686j) (GitHub Reviewed advisory; published May 16, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=3.0.5. Fixed: 3.0.7.
- Actor/input: JSON-derived attrs passed to cookie APIs
- Mechanism: assign changes merged attrs object's prototype; downstream for-in serializes inherited attrs.
- Scope: per-instance, Object.prototype untouched
- Attributed effect: Unexpected cookie attributes; real cookie scope/flags depend on browser rules.
- Control: Upgrade; allowlist cookie attributes, own-copy and own enumeration.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-053 — protobufjs generated message constructors

- Source: [GHSA-fx83-v9x8-x52w](https://github.com/advisories/GHSA-fx83-v9x8-x52w) (GitHub Reviewed advisory; published May 12, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=7.5.5; 8.0.0–8.0.1. Fixed: 7.5.6; 8.0.2.
- Actor/input: attacker-controlled properties object to constructor/create helper
- Mechanism: Unsafe property assignment replaces instance prototype chain.
- Scope: message instance only
- Attributed effect: Inherited method/instanceof or field checks affected if consumed; binary-only decode not directly affected.
- Control: Upgrade; validate keyset before constructing.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
