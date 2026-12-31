# Source-backed variant patterns

These short original summaries are sufficient to use the cases as offline review cues. The exact advisory versions are historical; verify reviewed code independently. Published results were not reproduced by this repository.

| Source (consulted 2026-12-20) | Mechanism and review decision |
| --- | --- |
| [Symfony CVE-2026-149612](https://symfony.com/blog/cve-2026-149612-login-links-and-signature-based-remember-me-cookies-accept-each-other-s-signatures) (Dec 16, 2026; fixed 5.4.59/6.4.53/7.4.27/8.1.15/8.2.2) | Matching signed properties under same secret let login link and remember-me signatures cross purposes. Bind independently trusted purpose; don't infer every shared secret permits interchange. |
| [Symfony CVE-2026-149628](https://symfony.com/blog/cve-2026-149628-parameter-names-that-php-reads-differently-let-clients-change-uris-signed-by-urisigner) and [CVE-2026-152723](https://symfony.com/blog/cve-2026-152723-signature-bypass-in-symfony-ux-upload-via-a-nul-byte-in-upload-tokens) (Dec 16, 2026; core fix ranges vary, UX Upload 3.9.1) | Verifier and consumer normalize/parse parameters differently; restrictions depend on ingress, locale and storage. Authenticate exact effective values; a passing signature check alone doesn't validate later parsing. |
| [Symfony CVE-2026-48747](https://symfony.com/blog/cve-2026-48747-mailomat-webhook-parser-reads-the-hmac-algorithm-from-the-request-signature-algorithm-downgrade) (May 27, 2026; fixed 7.4.13/8.0.13) | Header-selected HMAC primitive rather than protocol SHA-256; potential downgrade, not automatic HMAC forgery. |
| [Dart jose CVE-2026-34240](https://github.com/advisories/GHSA-vm9r-h74p-hg97) (Mar 31, 2026; <=0.3.5, fixed 0.3.5+1) | Header-provided key could enter verification candidates outside trusted store. Parsing headers is safe for constrained discovery, not establishing trust. |
| [SimpleSAMLphp CVE-2016-9955](https://github.com/advisories/GHSA-p9cm-r7jg-8q3g) (reviewed Jun 5, 2019; fixed 1.14.11) | Boolean coercion treated OpenSSL verification error as success. Check exact result and error paths. |
| [node-jsonwebtoken CVE-2022-23540](https://github.com/advisories/GHSA-qwph-4952-7xr6) (Dec 21, 2022; fixed 9.0.0) and [fast-jwt CVE-2026-107720](https://github.com/advisories/GHSA-8wpc-h4q6-8fxv) (Jul 30, 2026; fixed 6.3.1) | Empty keys and unsigned-token checks allow bypass through different branches. Explicit allowlist alone is not proof of actual successful signature verification. |
| [PHP JWT Framework GHSA-6vvh-pxr4-25r7](https://github.com/advisories/GHSA-6vvh-pxr4-25r7) (Jun 6, 2026; jwt-library 3.4.10/4.0.7/4.1.7) | Experimental JWE wrap algorithm dropped its AEAD tag and did not verify it on input. Trace complete envelope across producer/consumer; application must register affected algorithm. |
| [simplesamlphp/xml-security CVE-2026-32600](https://github.com/advisories/GHSA-r353-4845-pr5p) (Mar 13, 2026; fixed 1.13.9/2.3.1) and [AWS PHP SDK GHSA-9c62-hqw2-gj46](https://github.com/aws/aws-sdk-php/security/advisories/GHSA-9c62-hqw2-gj46) (Nov 19, 2026; 3.383.1) | Variable attacker-influenced GCM tag length undermines integrity. Source impact differs (observable XML parsing vs read/write/known plaintext of object); require actual tag length, don't conflate consequences. |
| [mod_auth_openidc CVE-2021-32791](https://github.com/OpenIDC/mod_auth_openidc/security/advisories/GHSA-px3c-6x7j-3r9r) (Jul 24, 2021; fixed 2.4.9) | Fixed IV while key reused in GCM. Verify key/nonce pair and invocation count; fixed AAD alone not the defect. |
| [sm-crypto GHSA-vh45-f885-3848](https://github.com/advisories/GHSA-vh45-f885-3848) (Jul 23, 2026; fixed 0.5.0) | RNG checked browser window but fell back to weak values on Node. Review runtime/backend fallback not only package API name. |
| [elliptic GHSA-vjh7-7g9h-fjfh](https://github.com/advisories/GHSA-vjh7-7g9h-fjfh) (Feb 12, 2025; fixed 6.6.1) | Malformed signing input representations could cause repeated ECDSA nonce and expose private key given appropriate signatures. Require reachable signer and exact input handling, not generic ECDSA weakness. |
| [crypto-js CVE-2023-46233](https://github.com/advisories/GHSA-xwcq-pm8m-c4vf) (Oct 25, 2023; fixed 4.2.0) | One default PBKDF2 iteration made guesses cheap. Advisory correction explicitly distinguishes HMAC-SHA1 from raw SHA1; avoid unsubstantiated length-extension claim. |
| [CodeIgniter Shield GHSA-c5vj-f36q-p9vg](https://github.com/codeigniter4/shield/security/advisories/GHSA-c5vj-f36q-p9vg) (Mar 11, 2023; fixed 1.0.0-beta.4) | Password shucking if attacker has two related hash representations. Composition and migration matter, not just outer algorithm. |
| [jose-node-esm-runtime GHSA-4v4g-726h-xvfv](https://github.com/panva/jose/security/advisories/GHSA-4v4g-726h-xvfv) (Apr 15, 2021; 3.11.4) | CBC decrypt ran despite invalid MAC, potentially observable padding failure timing. Verify MAC before decrypt, not merely before returning plaintext. |
| [phpseclib CVE-2026-40194](https://github.com/advisories/GHSA-r854-jrxh-36qx) (Apr 10, 2026; fixed 1.0.28/2.0.53/3.0.51) | Variable-time MAC compare, but disconnect and session-specific keys limit practical attack. Do not award high severity to all timing discrepancies; require repeated observable same-context attempts. |

Advisories here are pattern exemplars; more historical cases remain in the repository-only research corpus. No external lookup is needed to apply the core review.

### 2026-12-29 follow-up

- [node-forge GHSA-v3vf-h8hh-9hjq](https://github.com/digitalbazaar/forge/security/advisories/GHSA-v3vf-h8hh-9hjq): resolve actual runtime conversion, including string-to-byte fallback and ignored encoding option, before attributing authenticity to approved text. [Offline details](offline-sources.md#forge-runtime-signature-encoding).

### 2026-12-30 follow-up

- [Net::SAML2 CVE-2026-160917](https://www.openwall.com/lists/oss-security/2026/12/29/2): distinguish a successful signature anywhere inside a document subtree from proof of the precise assertion's authenticated coverage and structural role after decryption. [Offline details](offline-sources.md#net-saml2-structured-signature-binding).

### 2026-12-31 follow-up

- [Needle CVE-2026-162148](https://github.com/tomas/needle/security/advisories/GHSA-v84f-5gh4-4x6q) and [Mojolicious CVE-2026-160289](https://openwall.com/lists/oss-security/2026/12/30/4): distinct library paths in a shared trust-state mechanism; trace request-local flags into actual reused agent options and later handshakes, including client-authentication scope. [Offline details](offline-sources.md#needle-and-mojolicious-tls-policy-isolation).
- [CPython CVE-2026-159501](https://mail.python.org/archives/list/security-announce%40python.org/thread/WUBVHC65VBB33ZEPHN5FZKN6Y64POSSZ/): trace pre-upgrade buffered input through the TLS handover to the relying post-upgrade reader; handshake success does not authenticate stale application buffers. [Offline details](offline-sources.md#cpython-tls-upgrade-buffer-provenance).
