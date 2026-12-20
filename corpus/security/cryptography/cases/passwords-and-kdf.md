# Password hashing and key derivation

9 distinct public records. Each source was consulted on 2026-12-20; statements about experiments/impact are attributed to the linked publication, not reproduced here.

## GHSA-q6mq-ch85-c8mm — Payload CMS

- Source: [maintainer advisory](https://github.com/payloadcms/payload/security/advisories/GHSA-q6mq-ch85-c8mm), published 2026-09-29.
- Versions: >=3.0.0,<3.90.0; >=4.0.0-canary.0,<4.0.0-canary.34. Fixed: 3.90.0; 4.0.0-canary.34.
- Conditions and input: Attacker obtains password hash copies from affected configuration.
- Mechanism: PBKDF2 work factor weaker than recommended.
- Reported consequence: Reduced resistance to offline guessing.
- Correction / review lesson: Upgrade and migrate older hashes on successful login.
- Evidence limits: Exact parameters not given in advisory; no claim that login directly bypassable.

## GHSA-7fj2-8x79-rjf4 — PHP bcrypt verifier

- Source: [maintainer advisory](https://github.com/php/php-src/security/advisories/GHSA-7fj2-8x79-rjf4), published 2023-02-15.
- Versions: branches before 8.0.28, 8.1.16, 8.2.3. Fixed: 8.0.28; 8.1.16; 8.2.3.
- Conditions and input: Malformed persisted/provided bcrypt hash reaches password_verify.
- Mechanism: Unexpected embedded delimiter in salt causes invalid parsing and buffer overread.
- Reported consequence: Advisory reports erroneous acceptance of passwords.
- Correction / review lesson: Upgrade PHP; constrain hash provenance and format.
- Evidence limits: Need influence over stored/accepted hash; normal password input alone does not show exploitability.

## GHSA-2cjv-6wg9-f4f3 — Strapi @strapi/core

- Source: [maintainer advisory](https://github.com/strapi/strapi/security/advisories/GHSA-2cjv-6wg9-f4f3), published 2025-10-16.
- Versions: <5.10.3. Fixed: 5.10.3.
- Conditions and input: Password created or updated beyond bcryptjs 72-byte input limit.
- Mechanism: Bcrypt truncation means suffix not authenticated; validation failed to account for effective bytes.
- Reported consequence: Passwords sharing effective prefix may validate.
- Correction / review lesson: Apply fix; enforce consistent byte-aware constraints or supported alternative password KDF.
- Evidence limits: Knowing arbitrary shorter password does not confer account access; do not silently truncate on new password creation.

## CVE-2020-7689 — bcrypt (npm)

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-5wg4-74h6-q47v), published 2020-08-20; alias GHSA-5wg4-74h6-q47v.
- Versions: <5.0.0. Fixed: 5.0.0.
- Conditions and input: Long password exceeds 255 bytes and enters affected binding.
- Mechanism: Incorrect truncation for oversized passwords due to length handling.
- Reported consequence: Different effective inputs can map unexpectedly to same password verifier.
- Correction / review lesson: Upgrade; apply supported byte length policy at boundaries.
- Evidence limits: Separate from inherent 72-byte bcrypt limitation; actual hash migration and password knowledge matter.

## GHSA-c5vj-f36q-p9vg — CodeIgniter Shield

- Source: [maintainer advisory](https://github.com/codeigniter4/shield/security/advisories/GHSA-c5vj-f36q-p9vg), published 2023-03-11.
- Versions: <1.0.0-beta.4. Fixed: 1.0.0-beta.4.
- Conditions and input: Attacker obtains Shield hash and corresponding unsalted SHA-384 password pre-hash from elsewhere.
- Mechanism: Composition of fast unsalted pre-hash and outer password hash permits shucking.
- Reported consequence: Less effective password resistance given both stored values.
- Correction / review lesson: Upgrade and refresh existing hashes; avoid unsafe prehash composition.
- Evidence limits: Not a direct online password bypass; requires both inputs.

## CVE-2020-5229 — Opencast

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-h362-m8f2-5x7c), published 2020-01-29; alias GHSA-h362-m8f2-5x7c.
- Versions: <7.6; >=8.0,<8.1. Fixed: 7.6; 8.1.
- Conditions and input: Attacker has database password hashes.
- Mechanism: MD5 with username-derived salt, which is not independently random.
- Reported consequence: More feasible offline password reconstruction.
- Correction / review lesson: Use bcrypt in fixed release; upgrade legacy hashes when passwords updated.
- Evidence limits: Hashes of existing accounts can retain legacy representation after software upgrade.

## CVE-2024-47182 — Dozzle

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-w7qr-q9fh-fj35), published 2024-09-26; alias GHSA-w7qr-q9fh-fj35.
- Versions: <8.5.3. Fixed: 8.5.3.
- Conditions and input: Attacker has password hash representation.
- Mechanism: Fast SHA-256 digest used for passwords without a deliberately costly password hash.
- Reported consequence: Reduced offline guessing resistance.
- Correction / review lesson: Switch to supported password hash as fixed release.
- Evidence limits: Fast digest can be suitable for sufficiently random tokens; not an online authentication bypass by itself.

## CVE-2023-46233 — crypto-js PBKDF2

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-xwcq-pm8m-c4vf), published 2023-10-25; alias GHSA-xwcq-pm8m-c4vf.
- Versions: <4.2.0. Fixed: 4.2.0.
- Conditions and input: Caller uses prior PBKDF2 defaults on low-entropy inputs.
- Mechanism: Default iteration count was one; derivation affords little added cost.
- Reported consequence: Offline guessing resistance substantially reduced.
- Correction / review lesson: Upgrade and configure protocol-appropriate KDF/parameters; migrate old values safely.
- Evidence limits: Advisory corrects initial length-extension assertion: HMAC-SHA1 is not plain SHA1; do not repeat disproven claim.

## CVE-2026-118782 — node-forge PKCS#12

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-jc66-7q78-782g), published 2026-10-27; alias GHSA-jc66-7q78-782g.
- Versions: <=1.4.0. Fixed: 1.4.1.
- Conditions and input: Input-controlled PKCS#12 MAC/PBE iteration count can be zero or negative.
- Mechanism: KDF hash loop skipped and derived bytes independent of password and salt.
- Reported consequence: MAC forgery and constant-key encrypted content as reported.
- Correction / review lesson: Reject invalid iteration values and upgrade.
- Evidence limits: PBES2/PBKDF2 path excluded; verify exact format and parser selection.
