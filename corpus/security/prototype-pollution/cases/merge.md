# merge — 10 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-001 — Lodash merge/defaultsDeep (three related fixes)

- Source: [GHSA-fvqr-27wr-82fm](https://github.com/advisories/GHSA-fvqr-27wr-82fm) (GitHub Reviewed advisory; published Jul 26, 2018; consulted 2026-12-20). [Related report 1](https://github.com/advisories/GHSA-4xc9-xhrj-v574). [Related report 2](https://github.com/advisories/GHSA-jf85-cpcp-j695). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: lodash <4.17.5, <4.17.11, defaultsDeep <4.17.12. Fixed: 4.17.5, 4.17.11, 4.17.12; standalone/defaultsdeep 4.6.1 (see package ranges).
- Actor/input: untrusted object into defaultsDeep/merge/mergeWith
- Mechanism: Recursive traversal follows inherited prototype; first report uses __proto__, later reports constructor/prototype; defaultsDeep fix needed separately.
- Scope: shared Object.prototype; inherited values across objects in realm
- Attributed effect: Primitive reported; consequence depends on application consumption.
- Control: Upgrade applicable package and enforce own-key target traversal and recursive schema.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-002 — merge-deep

- Source: [GHSA-r6rj-9ch6-g264](https://github.com/advisories/GHSA-r6rj-9ch6-g264) (GitHub Reviewed advisory; published Jun 7, 2021; consulted 2026-12-20). [Related report 1](https://securitylab.github.com/advisories/GHSL-2020-160-merge-deep/). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <3.0.3. Fixed: 3.0.3.
- Actor/input: untrusted merge source
- Mechanism: Partial guard rejects __proto__ but traversal through constructor still reaches Object.prototype; mutation can precede exception.
- Scope: shared Object.prototype
- Attributed effect: Primitive persists even if merge throws; auth bypass in report illustrative, not universal.
- Control: Filter each segment and reject inherited destination; upgrade.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-003 — hoek

- Source: [GHSA-jp4x-w63m-7wgm](https://github.com/advisories/GHSA-jp4x-w63m-7wgm) (GitHub Reviewed advisory; published Apr 26, 2018; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <4.2.1; 5.0.0–<5.0.3. Fixed: 4.2.1; 5.0.3.
- Actor/input: unvalidated JSON object into merge/applyToDefaults
- Mechanism: Recursive merge descends through a prototype-related own source key.
- Scope: shared Object.prototype
- Attributed effect: Additional inherited properties; potential DoS where existing properties overwritten.
- Control: Upgrade and restrict own data keys.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-007 — @phun-ky/defaults-deep

- Source: [GHSA-mj3g-7xcc-x4vh](https://github.com/advisories/GHSA-mj3g-7xcc-x4vh) (GitHub Reviewed advisory; published Jun 9, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <2.0.5. Fixed: 2.0.5.
- Actor/input: attacker-influenced defaults objects
- Mechanism: Recursive merge fails to reject prototype-related path keys.
- Scope: shared Object.prototype
- Attributed effect: Integrity of inherited properties; later logic/DoS conditional.
- Control: Reject unsafe keys at all depths and upgrade.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-010 — @feathersjs/commons

- Source: [GHSA-28xv-ph75-77wh](https://github.com/feathersjs/feathers/security/advisories/GHSA-28xv-ph75-77wh) (maintainer advisory; published Jun 4, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 4.0.0–4.5.19; 5.0.0–5.0.44. Fixed: 4.5.20; 5.0.45.
- Actor/input: consumer passes parsed untrusted source to exported _.merge
- Mechanism: Object.keys correctly selects own source keys but recursive destination lookup reaches inherited Object.prototype.
- Scope: shared Object.prototype
- Attributed effect: Library primitive; advisory explicitly finds no first-party Feathers route using helper.
- Control: Upgrade or replace helper; prove consuming-app flow separately.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-011 — rangy

- Source: [GHSA-65rp-mhqf-8gj3](https://github.com/advisories/GHSA-65rp-mhqf-8gj3) (GitHub Reviewed advisory; published Feb 24, 2023; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=1.3.1. Fixed: none listed.
- Actor/input: untrusted data into extend
- Mechanism: rangy-core recursive merge can modify Object.prototype.
- Scope: shared Object.prototype
- Attributed effect: Prototype writes; downstream effects not shown.
- Control: Avoid affected helper; use validated replacement.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-012 — mockjs

- Source: [GHSA-mh8j-9jvh-gjf6](https://github.com/advisories/GHSA-mh8j-9jvh-gjf6) (GitHub Reviewed advisory; published Dec 8, 2023; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=1.1.0. Fixed: none listed.
- Actor/input: controlled object into Util.extend or exposed extending helpers
- Mechanism: No check that attribute resolves to object prototype; recursive merging can alter shared attributes.
- Scope: shared object prototype
- Attributed effect: Unexpected attributes or modification of standard methods; application effect conditional.
- Control: Allowlist keys or replace affected utility.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-013 — Quasar

- Source: [GHSA-3r53-75j5-3g7j](https://github.com/quasarframework/quasar/security/advisories/GHSA-3r53-75j5-3g7j) (maintainer advisory; published Jul 23, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=2.21.4. Fixed: 2.22.0.
- Actor/input: untrusted or partially trusted object into exported deep extend
- Mechanism: Deep recursion assigns source keys to target without excluding inherited prototype objects.
- Scope: shared Object.prototype
- Attributed effect: Library primitive; no universal endpoint or gadget claimed.
- Control: Upgrade; validate deep merge destination and source.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-016 — jQuery

- Source: [GHSA-6c3j-c64m-qhgq](https://github.com/advisories/GHSA-6c3j-c64m-qhgq) (GitHub Reviewed advisory; published Apr 26, 2019; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: npm jquery >=1.1.4 <3.4.0. Fixed: 3.4.0.
- Actor/input: unvalidated source object into deep extend
- Mechanism: Recursive merge over enumerable own prototype-related key can modify native Object.prototype.
- Scope: shared Object.prototype
- Attributed effect: Primitive; XSS in susceptible consuming products conditional.
- Control: Upgrade; constrain merge keys and target lookup.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-018 — Vuetify

- Source: [GHSA-3jp5-5f8r-q2wg](https://github.com/advisories/GHSA-3jp5-5f8r-q2wg) (GitHub Reviewed advisory; published Dec 12, 2025; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: >=2.2.0-beta.2 <3.0.0-alpha.10. Fixed: 3.0.0-alpha.10; 2.x EOL.
- Actor/input: untrusted preset into defaults merge
- Mechanism: mergeDeep internally merges attacker-controlled preset into options, reaching prototype.
- Scope: shared realm; SSR may affect server process
- Attributed effect: Prototype pollution; security and DoS effects depend on consuming code.
- Control: Upgrade/migrate EOL versions; trusted preset schema.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
