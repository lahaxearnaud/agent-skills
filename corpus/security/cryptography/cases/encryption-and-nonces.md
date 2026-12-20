# Encryption, tag integrity and nonce use

7 distinct public records. Each source was consulted on 2026-12-20; statements about experiments/impact are attributed to the linked publication, not reproduced here.

## GHSA-6vvh-pxr4-25r7 — web-token/jwt-framework (experimental ChaCha20Poly1305)

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-6vvh-pxr4-25r7), published 2026-06-06.
- Versions: jwt-experimental <=4.1.6; jwt-library <3.4.10, >=4.0.0,<4.0.7, >=4.1.0,<4.1.7. Fixed: jwt-library 3.4.10, 4.0.7, 4.1.7; jwt-experimental none listed separately.
- Conditions and input: Experimental JWE algorithm explicitly registered; attacker can influence encrypted key envelope.
- Mechanism: Generated tag discarded during encryption and omitted at decryption.
- Reported consequence: Advisory attributes undetected manipulation of wrapped key; further token consequences require other path.
- Correction / review lesson: Carry required tag in envelope and pass exact tag to validation; upgrade/disable experimental mode.
- Evidence limits: Wire-format compatibility changes; package split statuses must be verified.

## CVE-2026-32600 — simplesamlphp/xml-security

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-r353-4845-pr5p), published 2026-03-13; alias GHSA-r353-4845-pr5p.
- Versions: <1.13.9; >=2.0.0,<2.3.1. Fixed: 1.13.9; 2.3.1.
- Conditions and input: Untrusted encrypted XML, variable-sized parsed tag and repeated observable decryption/parse outcomes.
- Mechanism: Truncated tag accepted by underlying GCM API because caller did not enforce length.
- Reported consequence: Advisory describes forgery and confidentiality loss; static symmetric key can need rotation.
- Correction / review lesson: Require full protocol tag length before authenticated decryption; upgrade.
- Evidence limits: Scope depends on key lifecycle, encryption format and oracle visibility; no generalized SAML account takeover.

## GHSA-9c62-hqw2-gj46 — Amazon S3 Encryption Client for PHP

- Source: [maintainer advisory](https://github.com/aws/aws-sdk-php/security/advisories/GHSA-9c62-hqw2-gj46), published 2026-11-19.
- Versions: 3.148.0–3.383.0. Fixed: 3.383.1.
- Conditions and input: Actor can read/write object, knows or guesses plaintext, and can repeat writes.
- Mechanism: GCM tag length accepted from object metadata rather than trusted format.
- Reported consequence: Conditional same-length plaintext forgery; vendor explicitly excludes key/plaintext disclosure.
- Correction / review lesson: Upgrade to fixed SDK and enforce protocol tag length.
- Evidence limits: Do not conflate access to ciphertext with arbitrary decrypt oracle.

## CVE-2026-119186 — node-forge AES-GCM

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-5cwg-6vw7-rj6p), published 2026-10-27; alias GHSA-5cwg-6vw7-rj6p.
- Versions: <=1.4.0. Fixed: 1.4.1.
- Conditions and input: Attacker-controlled or erroneously configured tagLength reducing authentication to empty tag.
- Mechanism: Missing tagLength validation allowed empty calculated tag and comparison success.
- Reported consequence: Arbitrary ciphertext/AAD accepted under affected option.
- Correction / review lesson: Validate numeric tag length against permitted protocol sizes and upgrade; avoid attacker-controlled lengths.
- Evidence limits: Default full tag not affected by this specific option path; protocol should fix length, not allow all library options.

## CVE-2026-118776 — node-forge CBC/ECB padding

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-2vgq-wchc-25w7), published 2026-10-27; alias GHSA-2vgq-wchc-25w7.
- Versions: <=1.4.0. Fixed: 1.4.1.
- Conditions and input: Unauthenticated or malformed ciphertext reaches affected mode and padding routine.
- Mechanism: Unpadding accepted malformed counts/mismatched bytes and removed more than one block.
- Reported consequence: Silent truncation or acceptance of invalid ciphertext.
- Correction / review lesson: Upgrade; authenticate ciphertext before interpreting it or use AEAD.
- Evidence limits: Padding fix alone does not authenticate CBC/ECB or eliminate an observable padding oracle.

## GHSA-px3c-6x7j-3r9r — mod_auth_openidc

- Source: [maintainer advisory](https://github.com/OpenIDC/mod_auth_openidc/security/advisories/GHSA-px3c-6x7j-3r9r), published 2021-07-24.
- Versions: <=2.4.8.4. Fixed: >=2.4.9.
- Conditions and input: Repeated AES-GCM encryption with reused key and static IV.
- Mechanism: Repeated nonce under same key compromises GCM guarantees.
- Reported consequence: Vendor reports weakened security of encryption.
- Correction / review lesson: Use nonce-generating cjose routines in fixed release.
- Evidence limits: Static AAD by itself is not a nonce defect; concrete impact depends on accessible ciphertexts.

## GHSA-c2cp-4qw8-q4jg — crypto11 / HSM GCM (Go)

- Source: [maintainer advisory](https://github.com/eclipse-keypont/crypto11/security/advisories/GHSA-c2cp-4qw8-q4jg), published 2026-10-22.
- Versions: ThalesGroup <=1.7.0-rc1; ThalesIgnite <=1.2.5; eclipse-keypont <=1.6.8; v2 <=2.0.0-rc8. Fixed: v2 2.0.0-rc9; other paths none listed.
- Conditions and input: GCM called with empty/wrong-length IV on permissive HSM, or affected HSM-IV mode.
- Mechanism: Wrapper forwards invalid IV and mishandles token-generated IV in some modes.
- Reported consequence: Repeated keystream or wrong IV/DoS under described configuration.
- Correction / review lesson: Upgrade to corrected v2; enforce nonce length and ensure actual HSM-selected IV is returned/persisted.
- Evidence limits: Cross-ecosystem case transferable to mobile native/managed-key adapters; depends on HSM behavior.
