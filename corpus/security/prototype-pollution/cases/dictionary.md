# dictionary — 3 public records

Original summaries, source consulted 2026-12-20. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-032 — flat-to-nested

- Source: [GHSA-hp36-v28f-w3r4](https://github.com/advisories/GHSA-hp36-v28f-w3r4) (GitHub Reviewed advisory; published Jun 16, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=1.1.1. Fixed: 1.1.2.
- Actor/input: attacker-influenced IDs and parent IDs to convert
- Mechanism: Plain-object temporary lookup tables use dynamic keys without own guards; inherited object can receive write.
- Scope: shared Object.prototype
- Attributed effect: Primitive; downstream consequences depend on service.
- Control: Use Map or null-prototype dictionaries and validate IDs.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-033 — Vue I18n locale key operations

- Source: [GHSA-mp7h-j8pr-w35w](https://github.com/advisories/GHSA-mp7h-j8pr-w35w) (GitHub Reviewed advisory; published Oct 10, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: vue-i18n >=7.0.0 <=11.4.13; 12.0.0-alpha.1–alpha.4; core package ranges differ. Fixed: 11.4.14; 12.0.0-alpha.5; bridge no fix listed.
- Actor/input: untrusted locale or message/date/number config keys
- Mechanism: Inherited container lookup selects Object.prototype, global Object or built-in functions for merge; set methods may instead replace container prototype.
- Scope: shared built-ins or local/shared config object depending on method; browser and SSR
- Attributed effect: Pollution or unexpected translations/formatting; no blanket XSS/RCE.
- Control: Upgrade; validate locale IDs and own lookup for containers.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-051 — tough-cookie

- Source: [GHSA-72xf-g2v4-qvf3](https://github.com/advisories/GHSA-72xf-g2v4-qvf3) (GitHub Reviewed advisory; published Jul 1, 2023; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <4.1.3. Fixed: 4.1.3.
- Actor/input: untrusted cookies to CookieJar with rejectPublicSuffixes=false
- Mechanism: Cookie store initialization uses unsafe objects indexed by cookie-controlled values.
- Scope: prototype pollution reported under nondefault mode
- Attributed effect: Scope/impact depends on store and mode; not ordinary default cookie handling.
- Control: Upgrade and avoid unsafe mode; use safe dictionaries.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.
