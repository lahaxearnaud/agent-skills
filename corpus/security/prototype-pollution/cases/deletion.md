# deletion — 2 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-022 — object-path del

- Source: [GHSA-8v63-cqqc-6r2c](https://github.com/advisories/GHSA-8v63-cqqc-6r2c) (GitHub Reviewed advisory; published Sep 20, 2021; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <0.11.8. Fixed: 0.11.8.
- Actor/input: controlled path into del
- Mechanism: Deletion function can reach inherited prototype and delete default properties.
- Scope: shared Object.prototype
- Attributed effect: Deletion/alteration of default behavior, not arbitrary chosen-value write.
- Control: Upgrade; guard delete path and restrict own target.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-026 — Lodash unset/omit and array bypass

- Source: [GHSA-xxjr-mmjv-4gpg](https://github.com/lodash/lodash/security/advisories/GHSA-xxjr-mmjv-4gpg) (maintainer advisory; published Jan 21, 2026; consulted 2026-12-20). [Related report 1](https://github.com/lodash/lodash/security/advisories/GHSA-f23m-r3pf-42rh). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: lodash >=4.0.0 <4.17.23; follow-up >=4.17.23 <4.18.1; standalone packages <4.18.0. Fixed: 4.17.23 initial; 4.18.1 full package follow-up; standalone 4.18.0.
- Actor/input: user path into unset/omit
- Mechanism: Paths reach shared prototypes for deletion; initial string-only guard misses array-coerced segments.
- Scope: Object/Number/String prototype members
- Attributed effect: Deletion only, cannot assign arbitrary replacement value.
- Control: Upgrade; enforce canonical segment types and own deletion.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
