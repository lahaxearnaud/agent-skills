# parse — 10 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-036 — minimist (initial + follow-up)

- Source: [GHSA-vh95-rmgr-6w4m](https://github.com/advisories/GHSA-vh95-rmgr-6w4m) (GitHub Reviewed advisory; published Apr 3, 2020; consulted 2026-12-20). [Related report 1](https://github.com/advisories/GHSA-xvch-5gv4-984h). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <0.2.1; 1.0.0–<1.2.3 initial; later <0.2.4 and 1.0.0–<1.2.6. Fixed: 0.2.1; 1.2.3 initial; 0.2.4; 1.2.6 follow-up.
- Actor/input: attacker controls argv passed to parser
- Mechanism: Unsanitized dotted arguments reach prototype; subsequent report identifies setKey still affected.
- Scope: shared Object.prototype
- Attributed effect: Inherited attributes or crash in initial report; no assumed network endpoint.
- Control: Upgrade to full follow-up fix; validate argument sources and paths.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-037 — yargs-parser

- Source: [GHSA-p9pc-299p-vxgp](https://github.com/advisories/GHSA-p9pc-299p-vxgp) (GitHub Reviewed advisory; published Sep 4, 2020; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=5.0.0; 6–<13.1.2; 14–<15.0.1; 16–<18.1.1. Fixed: 5.0.1; 13.1.2; 15.0.1; 18.1.1.
- Actor/input: attacker controls supplied CLI arguments
- Mechanism: Dotted keys allow prototype traversal during argument construction.
- Scope: shared Object.prototype
- Attributed effect: Primitive, only where argv untrusted.
- Control: Upgrade and allowlist recognized args.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-038 — qs protection bypass

- Source: [GHSA-gqgv-6jq5-jjj9](https://github.com/advisories/GHSA-gqgv-6jq5-jjj9) (GitHub Reviewed advisory; published Apr 30, 2020; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <6.0.4; 6.1.x <6.1.2; 6.2.x <6.2.3; 6.3.x <6.3.2. Fixed: 6.0.4; 6.1.2; 6.2.3; 6.3.2.
- Actor/input: arbitrary query text into qs.parse
- Mechanism: Bracket syntax allows bypass of prior protection; prototype alteration reported.
- Scope: advisory reports Object prototype; exact target depends on parse path
- Attributed effect: Potential DoS/code execution in specific circumstances, no gadget shown.
- Control: Upgrade and validate decoded keys, not raw bracket syntax.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-040 — AdonisJS bodyparser initial + incomplete fix

- Source: [GHSA-f5x2-vj4h-vg4c](https://github.com/advisories/GHSA-f5x2-vj4h-vg4c) (GitHub Reviewed advisory; published Feb 6, 2026; consulted 2026-12-20). [Related report 1](https://github.com/advisories/GHSA-qcm7-3vpr-hj5h). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=10.1.2; 11.0.0-next.0–next.8 initial; 10.1.3–10.1.4 and 11.0.0-next.9–11.0.1 follow-up. Fixed: 10.1.3/11.0.0-next.9 initial; 10.1.5/11.0.3 full follow-up.
- Actor/input: unauthenticated multipart form field names under BodyParserMiddleware
- Mechanism: Initial unsafe field assignment; follow-up null-prototype root not sufficient because helper constructs ordinary nested objects.
- Scope: shared Object.prototype in server process
- Attributed effect: Remote primitive documented; auth bypass/RCE conditional on gadgets.
- Control: Upgrade full fix; validate every segment/allocate safe nested targets.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-041 — parse-nested-form-data

- Source: [GHSA-xp7r-j8r6-j9h3](https://github.com/advisories/GHSA-xp7r-j8r6-j9h3) (GitHub Reviewed advisory; published May 12, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=1.0.0. Fixed: 1.0.1.
- Actor/input: attacker-influenced FormData field names
- Mechanism: handlePathPart reads/writes dynamic object segments without exclusion; inherited prototype becomes traversal target.
- Scope: shared Object.prototype; array-digit path not demonstrated vulnerable
- Attributed effect: Primitive; impact conditional on downstream use.
- Control: Validate segments before branching, upgrade.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-042 — Conform

- Source: [GHSA-624g-8qjg-8qxf](https://github.com/edmundhung/conform/security/advisories/GHSA-624g-8qjg-8qxf) (maintainer advisory; published Apr 23, 2024; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=1.1.0; 0.x affected per notice. Fixed: 1.1.1; 0.9.2.
- Actor/input: form or URL parameters to parseWith helpers
- Mechanism: Nested field traversal checks truthy property rather than own/validated key.
- Scope: shared prototype mutation reported
- Attributed effect: Affected applications using server-side form validation; no automatic XSS.
- Control: Upgrade; validate before nested object build, not only after.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-043 — Qwik City

- Source: [GHSA-xqg6-98cw-gxhq](https://github.com/QwikDev/qwik/security/advisories/GHSA-xqg6-98cw-gxhq) (maintainer advisory; published Feb 3, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <1.19.0. Fixed: 1.19.0.
- Actor/input: unauthenticated POST FormData
- Mechanism: formToObj expands dotted names without sanitization.
- Scope: shared Object.prototype
- Attributed effect: Remote primitive reported; privilege bypass conditional.
- Control: Upgrade; reject unsafe segments before build.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-044 — @rvf/set-get

- Source: [GHSA-c567-44rc-m5hq](https://github.com/advisories/GHSA-c567-44rc-m5hq) (GitHub Reviewed advisory; published May 6, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 6.0.0–<6.0.4; 7.0.0–<7.0.2. Fixed: 6.0.4; 7.0.2.
- Actor/input: HTTP forms passed to parseFormData/createValidator via @rvf/core
- Mechanism: Underlying setPath traverses user-controlled segments without guard, even via default preprocessor.
- Scope: shared Object.prototype
- Attributed effect: Public library primitive plus default consumer path reported, RCE not automatic.
- Control: Upgrade resolved transitive package; reject unsafe keys before traversal.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-045 — @orpc/client

- Source: [GHSA-m272-9rp6-32mc](https://github.com/advisories/GHSA-m272-9rp6-32mc) (GitHub Reviewed advisory; published Mar 2, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=1.13.5. Fixed: 1.13.6.
- Actor/input: RPC serialized meta/maps path data
- Mechanism: Deserializer processes attacker-controlled metadata with unsanitized traversal/write segments.
- Scope: shared Object.prototype
- Attributed effect: Remote primitive in affected RPC decode; additional impacts depend on app.
- Control: Upgrade; constrain path metadata and own containers.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-048 — ini

- Source: [GHSA-qqgx-2p2h-9c37](https://github.com/advisories/GHSA-qqgx-2p2h-9c37) (GitHub Reviewed advisory; published Dec 10, 2020; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <1.3.6. Fixed: 1.3.6.
- Actor/input: untrusted INI file parsed by application
- Mechanism: Parser accepts prototype-related keys/sections as nested object writes.
- Scope: application prototype pollution per notice
- Attributed effect: Additional security impact depends on use.
- Control: Upgrade; restrict config provenance and keys.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
