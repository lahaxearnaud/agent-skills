# application — 4 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-006 — GraphQL Tools mergeDeep

- Source: [GHSA-7mx3-vvmw-hjmv](https://github.com/advisories/GHSA-7mx3-vvmw-hjmv) (GitHub Reviewed advisory; published Sep 8, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=12.0.0. Fixed: 12.0.1.
- Actor/input: unauthenticated query aliases causing colliding subgraph response keys
- Mechanism: Result merge follows inherited objects and mutates Function.prototype method used by later requests.
- Scope: shared Function.prototype, same process
- Attributed effect: Advisory reports subsequent requests fail until restart on affected supergraph.
- Control: Upgrade; own destination lookup and reject unsafe alias traversal.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-015 — joi

- Source: [GHSA-6w3j-5fw6-r9vr](https://github.com/advisories/ghsa-6w3j-5fw6-r9vr) (GitHub Reviewed advisory; published Aug 19, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 16.0.0–17.1.1 (no patch listed); 17.2.0–<17.13.6; 18.0.0–<18.2.5. Fixed: 17.13.6; 18.2.5.
- Actor/input: untrusted custom message/schema configuration, not ordinary validated data
- Mechanism: Language-key lookup reuses inherited built-ins instead of new objects; writes to Object.prototype or Object statics.
- Scope: shared prototypes or Object function
- Attributed effect: Potential inherited flag influence; validation of normal payload alone not affected.
- Control: Upgrade; do not expose schema-construction config and check own keys.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-059 — ApostropheCMS browser query parse

- Source: [GHSA-m2m5-rw3w-cwmj](https://github.com/advisories/ghsa-m2m5-rw3w-cwmj) (GitHub Reviewed advisory; published Oct 2, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 4.x before 4.33.0 (metadata <4.33.0). Fixed: 4.33.0.
- Actor/input: authenticated visitor opens crafted URL; admin UI parses query
- Mechanism: Nested parseQuery descends inherited objects; Vue element property enumeration consumes inherited property.
- Scope: shared Object.prototype in victim browser realm
- Attributed effect: Advisory reports source-to-DOM XSS chain in authenticated UI, separate from server-side case.
- Control: Upgrade and sanitize parser before nested writes.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-060 — Faye Node server

- Source: [GHSA-jjw8-39g8-f727](https://github.com/faye/faye/security/advisories/GHSA-jjw8-39g8-f727) (maintainer advisory; published Sep 14, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 0.8.0–1.4.1. Fixed: 1.4.2.
- Actor/input: client network access to affected server
- Mechanism: Plain objects used for dynamic keys; vendor reports inherited connection reference in process.
- Scope: shared realm, circular references
- Attributed effect: In-memory engine crashes on publish; possible message theft with other engines/transport; exact trigger withheld by maintainer.
- Control: Upgrade, safe dictionary keys, inspect engine and containment.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
