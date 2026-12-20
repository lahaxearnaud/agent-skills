# reference — 1 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-039 — flatted

- Source: [GHSA-rf6f-7fwh-wjgh](https://github.com/WebReflection/flatted/security/advisories/GHSA-rf6f-7fwh-wjgh) (maintainer advisory; published Mar 19, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=3.4.1. Fixed: 3.4.2.
- Actor/input: untrusted serialized graph input to parse
- Mechanism: Resolver accepts arbitrary string as array index; inherited getter yields live Array.prototype reference assigned to output.
- Scope: escaped live Array.prototype reference; later consumer write required
- Attributed effect: Indirection primitive, not direct global mutation by parser alone.
- Control: Upgrade; require valid own numeric indices and reject unexpected references.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
