# distribution

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-038 — polyfill.io CDN (pdoc and Fides)

- Source: [GHSA-5vgj-ggm4-fg62](https://github.com/mitmproxy/pdoc/security/advisories/GHSA-5vgj-ggm4-fg62); published 2024-06-25; consulted 2026-12-20; Public security advisory.
- Versions: pdoc <14.5.1 math mode; Fides <2.39.1 legacy browser; correction 14.5.1; 2.39.1; domain neutralized per Fides.
- Actor/conditions: Compromised external CDN; applicable generated path.
- Mechanism: Browser loads mutable remote code.
- Reported/conditional impact: Potential malicious scripting; Fides no observed exploitation.
- Control and limitations: Remove/rebuild or verified bytes; related GHSA-cvw4-c69g-7v7m grouped; historical domain conditions. Related: [1](https://github.com/advisories/GHSA-cvw4-c69g-7v7m).

## SC-049 — Cosign Rekor binding regression

- Source: [GHSA-whqx-f9j3-ch6m](https://github.com/sigstore/cosign/security/advisories/GHSA-whqx-f9j3-ch6m); published 2026-01-09; consulted 2026-12-20; Public security advisory.
- Versions: <=2.6.1 and <=3.0.3 applicable legacy/trusted-root mode; predecessor <=1.11.1; correction 2.6.2/3.0.4; earlier 1.12.0.
- Actor/conditions: Compromised signing identity/key, relevant flags.
- Mechanism: Unrelated transparency log entry accepted.
- Reported/conditional impact: Signing event not auditable.
- Control and limitations: Bind digest/signature/key; default v3 new format unaffected; GHSA-8gw7-4j42-w388 grouped. Related: [1](https://github.com/advisories/GHSA-8gw7-4j42-w388).

## SC-050 — Cosign predicate validation

- Source: [GHSA-w6c6-c85g-mmv6](https://github.com/sigstore/cosign/security/advisories/GHSA-w6c6-c85g-mmv6); published 2026-04-06; consulted 2026-12-20; Public security advisory.
- Versions: <=3.0.5; <=2.6.2; correction 3.0.6; 2.6.3.
- Actor/conditions: Valid signed malformed or wrong-type attestation; affected invocation.
- Mechanism: Parsing/predicate problems incorrectly validate.
- Reported/conditional impact: False verification success.
- Control and limitations: Upgrade; check claims and predicate; not unsigned artifact bypass..

## SC-051 — sigstore-java

- Source: [GHSA-q4xm-6fjc-5f6w](https://github.com/advisories/GHSA-q4xm-6fjc-5f6w); published 2024-11-26; consulted 2026-12-20; Public security advisory.
- Versions: 1.0.0; correction 1.1.0.
- Actor/conditions: Valid signed bundle with mismatched log entry.
- Mechanism: Log entry not bound to artifact.
- Reported/conditional impact: False proof of logging.
- Control and limitations: Upgrade; distinct implementation, not unsigned artifact acceptance..
