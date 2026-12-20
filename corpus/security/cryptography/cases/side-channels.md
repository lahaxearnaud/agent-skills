# Verification side channels

6 distinct public records. Each source was consulted on 2026-12-20; statements about experiments/impact are attributed to the linked publication, not reproduced here.

## CVE-2019-18887 — Symfony HttpKernel UriSigner

- Source: [vendor advisory](https://symfony.com/blog/cve-2019-18887-use-constant-time-comparison-in-urisigner), published 2019-11-13.
- Versions: 2.8.0–2.8.51; 3.4.0–3.4.34; 4.2.0–4.2.11; 4.3.0–4.3.7. Fixed: 2.8.52; 3.4.35; 4.2.12; 4.3.8.
- Conditions and input: Remote caller can repeatedly submit signed URI verification attempts.
- Mechanism: Nonconstant-time comparison of expected vs supplied signature.
- Reported consequence: Vendor describes possible remote timing attack.
- Correction / review lesson: Use hash_equals and upgrade.
- Evidence limits: No measured remote timing or practical exploitation by this corpus; unsupported branches need migration.

## GHSA-4v4g-726h-xvfv — jose-node-esm-runtime

- Source: [maintainer advisory](https://github.com/panva/jose/security/advisories/GHSA-4v4g-726h-xvfv), published 2021-04-15.
- Versions: <3.11.4. Fixed: 3.11.4.
- Conditions and input: Adversary can submit encrypted JWE values and observe timing difference; CBC-HMAC suites.
- Mechanism: MAC verification and CBC decryption performed even when MAC invalid, with padding-dependent timing.
- Reported consequence: Potential plaintext recovery under observable oracle.
- Correction / review lesson: Verify MAC before CBC decryption; upgrade.
- Evidence limits: Uniform external error type alone not a timing guarantee.

## CVE-2026-32935 — phpseclib AES-CBC

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-94g3-g5v7-q4jg), published 2026-03-19; alias GHSA-94g3-g5v7-q4jg.
- Versions: 0.1.1–1.0.26; 2.0.0–2.0.51; 3.0.0–3.0.49. Fixed: 1.0.27; 2.0.52; 3.0.50.
- Conditions and input: Caller uses CBC and exposes decryption with observable timing.
- Mechanism: Padding handling potentially creates timing discrepancy.
- Reported consequence: Potential padding oracle, as stated by source.
- Correction / review lesson: Apply fix; authenticate before decryption or prefer AEAD.
- Evidence limits: Alternative confidentiality-only cipher modes in advisory are not integrity controls; exposure must be demonstrated.

## CVE-2026-40194 — phpseclib SSH2 MAC verification

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-r854-jrxh-36qx), published 2026-04-10; alias GHSA-r854-jrxh-36qx.
- Versions: >=0.1.1,<1.0.28; >=2.0.0,<2.0.53; >=3.0.0,<3.0.51. Fixed: 1.0.28; 2.0.53; 3.0.51.
- Conditions and input: Received SSH packet MAC compared to locally calculated MAC.
- Mechanism: PHP inequality can short-circuit on differing bytes.
- Reported consequence: Variable-time operation reported; practical remote attack constrained by disconnect and session-specific keys.
- Correction / review lesson: Switch to hash_equals in fixed release.
- Evidence limits: Explicit counterexample to automatic critical timing severity; repeated observations under same key not generally available.

## CVE-2026-72701 — Grav CMS

- Source: [maintainer advisory](https://github.com/advisories/GHSA-38p6-h87p-r4cg), published 2026-08-10; alias GHSA-38p6-h87p-r4cg.
- Versions: 2.0.15 confirmed in advisory. Fixed: 2.0.16 linked release; exact ranges not established in consulted excerpt.
- Conditions and input: Secret-derived nonce enters comparison during CSRF verification.
- Mechanism: Ordinary PHP strict equality may have data-dependent duration.
- Reported consequence: Reporter measured local primitive timing; no end-to-end remote result in source.
- Correction / review lesson: Use constant-time comparison and verify patched release.
- Evidence limits: Account/session scope, ability to repeat and network observability remain unknown.

## CVE-2019-10071 — Apache Tapestry

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-fgmr-vx7c-5wj6), published 2019-09-26; alias GHSA-fgmr-vx7c-5wj6.
- Versions: >=5.4,<5.4.5. Fixed: 5.4.5.
- Conditions and input: Repeated form MAC verification with observable timing differences; downstream execution consumer must be reachable.
- Mechanism: Ordinary String.equals compares HMAC values.
- Reported consequence: Advisory describes conditional RCE if valid MAC can be computed.
- Correction / review lesson: Use constant-time signature comparison; upgrade.
- Evidence limits: Java case as transferable pattern; do not imply arbitrary timing finding yields RCE.
