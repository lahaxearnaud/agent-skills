# Signatures, authenticated context and key selection

18 distinct public records. Sources were consulted on 2026-12-20 and 2026-12-29; statements about experiments/impact are attributed to the linked publication, not reproduced here.

## CVE-2026-149628 — Symfony HttpKernel / HttpFoundation

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-149628-parameter-names-that-php-reads-differently-let-clients-change-uris-signed-by-urisigner), published 2026-12-16.
- Versions: HttpKernel >=2.3.24,<5.4.59 or >=6,<6.4.53; HttpFoundation >=6.4,<6.4.53; >=7,<7.4.27; >=8,<8.1.15; >=8.2,<8.2.2. Fixed: 5.4.59/6.4.53 for HttpKernel; 6.4.53/7.4.27/8.1.15/8.2.2 for HttpFoundation.
- Conditions and input: Holder of signed URI; front server or locale permits discrepant parameter characters; fragments must be enabled for controller impact.
- Mechanism: URI verification and PHP request parameter parsing normalize names differently; the verified value may not be the consumed one.
- Reported consequence: Modification of signed parameters; fragment controller invocation and on older branches conditional callable execution, according to vendor.
- Correction / review lesson: Apply fixed components; verify and consume one canonical representation.
- Evidence limits: Actual ingress parser, locale, fragment settings and callable restrictions determine impact.

## CVE-2026-152723 — Symfony UX Upload

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-152723-signature-bypass-in-symfony-ux-upload-via-a-nul-byte-in-upload-tokens), published 2026-12-16.
- Versions: >=3.8.0,<3.9.1. Fixed: 3.9.1.
- Conditions and input: User permitted to upload; token handled by the affected parser and storage.
- Mechanism: NUL handling differs across the signer and handler parsers, so the handler could read fields not authenticated by the genuine token.
- Reported consequence: Vendor reports unauthorized file operations or bypassed upload policy, varying with storage adapter.
- Correction / review lesson: Reject token strings not exactly authenticated; constrain completed upload paths; vendor advises secret rotation if exploitation suspected.
- Evidence limits: Path knowledge and storage adapter matter; old forged renewable tokens may persist.

## CVE-2026-48747 — Symfony Mailomat Mailer

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-48747-mailomat-webhook-parser-reads-the-hmac-algorithm-from-the-request-signature-algorithm-downgrade), published 2026-05-27.
- Versions: >=7.2,<7.4.13; >=8.0,<8.0.13. Fixed: 7.4.13; 8.0.13.
- Conditions and input: Affected webhook integration; incoming header controls declared MAC algorithm.
- Mechanism: Verifier uses the header-selected algorithm rather than the protocol's SHA-256 requirement.
- Reported consequence: Algorithm downgrade; actual forgery depends on ability to compute a valid MAC under the accepted algorithm.
- Correction / review lesson: Pin HMAC-SHA256 and use constant-time comparison.
- Evidence limits: A broken hash collision does not automatically imply a practical HMAC forgery.

## CVE-2026-149612 — Symfony SecurityBundle / Security Core

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-149612-login-links-and-signature-based-remember-me-cookies-accept-each-other-s-signatures), published 2026-12-16.
- Versions: >=5.3,<5.4.59; >=6,<6.4.53; >=7,<7.4.27; >=8,<8.1.15; >=8.2,<8.2.2. Fixed: 5.4.59; 6.4.53; 7.4.27; 8.1.15; 8.2.2.
- Conditions and input: Both login links and signed remember-me enabled with matching signed properties and shared secret; possession of suitable token.
- Mechanism: Two token purposes used equivalent authenticated inputs under the same key.
- Reported consequence: Vendor describes exchanging token types to extend authentication or obtain full authentication.
- Correction / review lesson: Purpose-specific key derivation; separate acceptance policies and migration.
- Evidence limits: Prior login links can temporarily remain acceptable in the other context; see vendor migration details.

## CVE-2026-149608 — Symfony Mime DkimSigner

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-149608-dkimsigner-doesn-t-sign-the-headers-of-the-body-part-letting-recipients-change-what-a-signed-email-shows), published 2026-12-16.
- Versions: >=5.2,<5.4.59; >=6,<6.4.53; >=7,<7.4.27; >=8,<8.1.15; >=8.2,<8.2.2. Fixed: 5.4.59; 6.4.53; 7.4.27; 8.1.15; 8.2.2.
- Conditions and input: DKIM-signed email returned with recipient-controlled content or body length option.
- Mechanism: Body-part headers affecting interpretation were outside the signature set; recipient interpretation could differ while verification remained valid.
- Reported consequence: Misleading content displayed as signed by sender domain.
- Correction / review lesson: Authenticate relevant MIME headers and prevent injected duplicate headers.
- Evidence limits: Actual email composition/recipient behavior matters; explicit ignore configuration remains relevant.

## CVE-2026-152719 — Symfony UX Autocomplete

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-152719-information-exposure-in-symfony-ux-autocomplete-via-extra-options-signed-for-another-field), published 2026-12-16.
- Versions: >=2.15.0,<2.36.5; >=3.0.0,<3.9.1. Fixed: 2.36.5; 3.9.1.
- Conditions and input: A user can obtain signed extra options for one field; another field interprets an option differently.
- Mechanism: Signature validated options but failed to bind them to their destination field.
- Reported consequence: Vendor reports potentially unintended enumeration; options themselves cannot be forged.
- Correction / review lesson: Include endpoint path in signed context.
- Evidence limits: Target field security checks still apply; requires suitable field pair.

## CVE-2026-149647 — Symfony PSR HTTP Message Bridge

- Source: [vendor advisory](https://symfony.com/blog/cve-2026-149647-psr-7-bridge-lets-clients-bypass-urisigner-and-poison-httpcache-with-a-in-the-query-string), published 2026-12-16.
- Versions: <6.4.53; >=7,<7.4.27; >=8,<8.1.15; >=8.2,<8.2.2. Fixed: 6.4.53; 7.4.27; 8.1.15; 8.2.2.
- Conditions and input: PSR-7 adapter with query bag and URI query diverging; example RoadRunner setup and forwarded fragment delimiter.
- Mechanism: Signature verification used URI-derived query while controllers consumed a separate query representation.
- Reported consequence: Signed-parameter bypass, conditional controller invocation or cache-key confusion.
- Correction / review lesson: Reconcile query source and encode fragment delimiters consistently.
- Evidence limits: No PSR-7 bridge means this path is absent; distinguish adjacent CVE-2026-149628 parsing issue.

## CVE-2021-46743 — firebase/php-jwt

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-8xf4-w7qw-pjjw), published 2022-03-30; alias GHSA-8xf4-w7qw-pjjw.
- Versions: <6.0.0. Fixed: 6.0.0.
- Conditions and input: Multiple key types loaded in one key ring; key selection via token header.
- Mechanism: Selected verification key and algorithm could represent different cryptographic families.
- Reported consequence: Token forgery under an unintended key, as recorded by GHSA.
- Correction / review lesson: Upgrade and bind each permitted key to its allowed algorithm.
- Evidence limits: Record calls it a way to misuse the library; do not infer risk for fixed single-algorithm deployments.

## CVE-2016-9955 — SimpleSAMLphp

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-p9cm-r7jg-8q3g), published 2019-06-05; alias GHSA-p9cm-r7jg-8q3g.
- Versions: <1.14.11. Fixed: 1.14.11.
- Conditions and input: Signature-verification error on untrusted XML reaches PHP boolean coercion.
- Mechanism: OpenSSL verification error value is nonzero and could be interpreted as success.
- Reported consequence: Acceptance of invalid signatures.
- Correction / review lesson: Require exact success value and fail closed on errors.
- Evidence limits: Depends on reachability and actual verification result; valid signature alone does not establish account access.

## CVE-2026-34240 — Dart jose (appsup-dart/jose)

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-vm9r-h74p-hg97), published 2026-03-31; alias GHSA-vm9r-h74p-hg97.
- Versions: <=0.3.5. Fixed: 0.3.5+1.
- Conditions and input: Verifier accepts JWS/JWT and a header-supplied key outside configured trusted store.
- Mechanism: Untrusted JOSE header becomes a verification key candidate instead of restricting lookup to trusted keys.
- Reported consequence: Forged JWT/JWS accepted as valid, per advisory.
- Correction / review lesson: Upgrade; reject embedded header keys not matching configured key store.
- Evidence limits: Relevant to Dart verification on any target; app impact depends on claim consumption.

## CVE-2025-65945 — node-jws

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-869p-cjfg-cm3x), published 2025-12-04; alias GHSA-869p-cjfg-cm3x.
- Versions: <3.2.3; =4.0.0. Fixed: 3.2.3; 4.0.1.
- Conditions and input: createVerify() for HMAC, with user-controlled protected header or payload involved in secret lookup.
- Mechanism: HMAC verification path may use an improper secret selection.
- Reported consequence: Improper verification under documented preconditions.
- Correction / review lesson: Upgrade and resolve secrets from trusted context.
- Evidence limits: jws.verify(), asymmetric-only configurations and ordinary node-jsonwebtoken use excluded by advisory.

## CVE-2022-23540 — node-jsonwebtoken

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-qwph-4952-7xr6), published 2022-12-21; alias GHSA-qwph-4952-7xr6.
- Versions: <=8.5.1. Fixed: 9.0.0.
- Conditions and input: Unsigned token, missing algorithm allowlist, and falsy key in jwt.verify().
- Mechanism: Verifier default could select unsigned algorithm when key absent.
- Reported consequence: Signature-validation bypass.
- Correction / review lesson: Upgrade; explicitly require trusted verification algorithm and nonempty key.
- Evidence limits: All listed conditions needed; intentionally unsecured JWT not a trusted authentication token.

## CVE-2022-23541 — node-jsonwebtoken

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-hjrf-2m68-5959), published 2022-12-21; alias GHSA-hjrf-2m68-5959.
- Versions: <=8.5.1. Fixed: 9.0.0.
- Conditions and input: Symmetric and asymmetric modes share poorly constrained key resolution.
- Mechanism: Verification could treat asymmetric public material as HMAC secret.
- Reported consequence: Forged token accepted.
- Correction / review lesson: Enforce compatible algorithm/key types and upgrade.
- Evidence limits: Separate from CVE-2022-23540 empty-key path; mixed configuration required.

## CVE-2023-48238 — json-web-token (npm)

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-4xw9-cx39-r355), published 2023-11-17; alias GHSA-4xw9-cx39-r355.
- Versions: <=3.1.1 in consulted page. Fixed: 4.0.0.
- Conditions and input: RSA-based verifier with publicly available verification key; caller trusts header-selected algorithm.
- Mechanism: Header controls algorithm selection prior to authentication.
- Reported consequence: RSA/HMAC confusion and validation of forged claims.
- Correction / review lesson: Pin allowed algorithm and upgrade.
- Evidence limits: Search indexed metadata elsewhere says <4.0.0; use consulted advisory range and verify intermediate releases before version conclusions.

## CVE-2026-22817 — Hono JWK/JWKS middleware

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-f67f-6cw9-8mq4), published 2026-01-13; alias GHSA-f67f-6cw9-8mq4.
- Versions: <4.11.4. Fixed: 4.11.4.
- Conditions and input: Middleware uses a JWK without declared algorithm and does not adequately restrict accepted algorithms.
- Mechanism: Algorithm selected from unsigned header when key metadata lacks one.
- Reported consequence: Conditional forged-token acceptance or auth bypass.
- Correction / review lesson: Pin expected algorithm; upgrade.
- Evidence limits: Related CVE-2026-22818 describes same fallback and release; counted once here pending root-cause separation.

## CVE-2026-107720 — fast-jwt

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-8wpc-h4q6-8fxv), published 2026-07-30; alias GHSA-8wpc-h4q6-8fxv.
- Versions: <=6.3.0. Fixed: 6.3.1.
- Conditions and input: Synchronous empty string or null key and nonempty allowed-algorithm list.
- Mechanism: Falsy key bypasses preparation, while empty signature can bypass verification branch.
- Reported consequence: Unsigned token can be accepted even with allowed algorithm configured.
- Correction / review lesson: Reject empty key and require successful verification on every signed path; upgrade.
- Evidence limits: Asynchronous/empty buffer paths differ; allowlist alone is insufficient.

## CVE-2025-47934 — OpenPGP.js

- Source: [GitHub Reviewed advisory](https://github.com/advisories/GHSA-8qff-qr5q-5pr8), published 2025-05-19; alias GHSA-8qff-qr5q-5pr8.
- Versions: >=5.0.1,<=5.11.2; >=6.0.0-alpha.0,<=6.1.0. Fixed: 5.11.3; 6.1.1.
- Conditions and input: Attacker has valid signature and original plaintext; inline signed or signed-and-encrypted message verification.
- Mechanism: Verification result could refer to a different message than returned data.
- Reported consequence: False authenticity of returned message content.
- Correction / review lesson: Upgrade or follow documented detached verification workaround on exact returned data.
- Evidence limits: Detached-only verification and v4 excluded by source.

## GHSA-v3vf-h8hh-9hjq — node-forge / Ed25519 (browser or runtime without Buffer)

- Source: [maintainer advisory](https://github.com/digitalbazaar/forge/security/advisories/GHSA-v3vf-h8hh-9hjq), published and consulted 2026-12-29.
- Versions: >=0.7.4,<1.6.0. Fixed: 1.6.0.
- Conditions and input: Relevant runtime without global Buffer, string passed with UTF-8 encoding, actor influence over text and security-relevant signing/verification reliance.
- Mechanism: String adapter ignores encoding option and narrows code units into 8-bit bytes, losing high bits.
- Reported consequence: Maintainer reports a valid signature may authenticate bytes other than the approved message; old non-ASCII browser signatures can fail after corrected encoding.
- Correction / review lesson: Upgrade; explicitly encode validated canonical text into bytes and bind approval and consumption to exact authenticated bytes.
- Evidence limits: Node Buffer branch, non-string inputs and digest option excluded for reported mechanism. Not a primitive break or key compromise; application effect conditional. Finder Bhabani Sankar Das.

## CVE-2026-160917 — Net::SAML2

- Source: [CPAN Security Group announcement](https://www.openwall.com/lists/oss-security/2026/12/29/2), dated 2026-12-28, archived December 29; consulted 2026-12-30. Finders musicurgy and Dylan Tirandaz of Thoughtful Lab.
- Versions: >=0.86,<0.91. Fixed: 0.91.
- Conditions: Encrypted response path with configured decryption key and actor access to an IdP-signed element; consumer relies on selected assertion identity.
- Mechanism: ID-reference selection and actual valid-signature coverage can concern different nodes in the accepted structure.
- Reported consequence: SAML authentication bypass.
- Correction/review lesson: verify the exact expected structural node or allowed authenticated ancestor and consume only authenticated data after decryption/selection.
- Evidence limits: Calls without `key_file` are excluded for this path; the notice was read but linked patch/changelog not independently inspected; no payload or reproduction.

## CVE-2026-162148 — Needle (Node.js HTTPS transport)

- Source: [maintainer notice, CNA and fix diff](https://github.com/tomas/needle/security/advisories/GHSA-v84f-5gh4-4x6q), published 2026-12-28, consulted 2026-12-31.
- Versions: >=3.1.0,<3.5.3; >=4.0.0,<4.0.1. Fixed: 3.5.3; 4.0.1.
- Conditions: Same caller-supplied agent used for requests with different destination or trust/client authentication requirements; one request sets TLS options, later request uses inherited state.
- Mechanism: Request-local TLS settings written into caller agent options persist into subsequent requests.
- Reported consequence: Maintainer reports unintended disabled verification or client certificate use on later connections; CNA describes conditional on-path interception.
- Correction / review lesson: Upgrade; keep request options separate from shared agent and effective connections; verify custom-agent precedence and segregate by trust/identity policy.
- Evidence limits: No affected 2.x range inferred from no-patch statement; no private key export claim. Fix https://github.com/tomas/needle/commit/0c06ef374dd2a75d0a2f82e8a8201b5e14859698. Credits in advisory.

## CVE-2026-160289 — Mojolicious / Mojo::UserAgent (Perl)

- Source: [CPAN Security Group notice and linked fix diff](https://openwall.com/lists/oss-security/2026/12/30/4), published 2026-12-30, consulted 2026-12-31.
- Versions: >=9.31,<9.56. Fixed: 9.56.
- Conditions: User agent reused across an insecure request and a later request intended to verify the peer; later connection consumes stored options.
- Mechanism: Stored TLS options hash aliased rather than copied, retaining disabled verification setting even after insecure flag cleared.
- Reported consequence: Security group reports subsequent connections accept untrusted certificates; application data impact conditional.
- Correction / review lesson: Upgrade; copy options before per-call overrides and segregate connections by required policy.
- Evidence limits: Separate implementation from Needle, same transferable mutable state mechanism. Fix https://github.com/mojolicious/mojo/commit/3ccf436d2ac46b989e414ea388e5e9a0eefe0a71. Not an assertion of all TLS reuse defects.

## CVE-2026-159501 — CPython asyncio client-side streams

- Source: [Python security announcement, CNA version metadata and upstream main fix](https://mail.python.org/archives/list/security-announce%40python.org/thread/WUBVHC65VBB33ZEPHN5FZKN6Y64POSSZ/), published 2026-12-28, consulted 2026-12-31.
- Versions: CNA: <3.14.12; >=3.15.0,<3.15.4; >=3.16.0a1,<3.16.0a4; API-present client upgrade required. Fixed: CNA range endpoints 3.14.12, 3.15.4, 3.16.0a4; older branch release versions not independently established.
- Conditions: Client upgrades same connection from plaintext to TLS; unread plaintext can be influenced by on-path actor; post-upgrade reader trusts returned data.
- Mechanism: Pre-upgrade buffered input survives transition as application plaintext consumed after handshake.
- Reported consequence: Python security team reports data can be treated as from authenticated server when it was not authenticated.
- Correction / review lesson: Upgrade; enforce authenticated-byte provenance across upgrade; hand over pending data to authenticated protocol correctly or reject unexpected plaintext before trusted consumption.
- Evidence limits: Only client-side asyncio streams path described; do not generalize to server/all STARTTLS. Main fix https://github.com/python/cpython/commit/6be1383b865500c0bb854b20cffa2848e3d806db; backports noted in PR 164496. Application effect depends on consuming protocol.
