# Cryptographic misuse case corpus

Research snapshot dated 2026-12-20, updated 2026-12-31. The unit of analysis is a published flaw in a confidentiality, integrity, authenticity, password-resistance or unpredictability guarantee, not a primitive name or a score.

**52 distinct public records** were opened and reviewed: 28 GitHub Reviewed advisories, 15 maintainer/security-group notices, 8 vendor notices and one firsthand researcher report. All are paraphrased; source status refers to the source actually consulted. No code, exploit, target request, timing measurement or reproduction was executed.

| Family | Count | Case notes |
| --- | ---: | --- |
| Signatures, authenticated context and key selection | 22 | [Cases](cases/signatures-and-context.md) |
| Encryption, tag integrity and nonce use | 7 | [Cases](cases/encryption-and-nonces.md) |
| Randomness, entropy and key material | 8 | [Cases](cases/entropy-and-keys.md) |
| Password hashing and key derivation | 9 | [Cases](cases/passwords-and-kdf.md) |
| Verification side channels | 6 | [Cases](cases/side-channels.md) |
| Total | 52 | [Structured records](cases.json) |

## Method and coverage

Public searches targeted PHP/Symfony, Node/browser JS, Dart/Flutter, authenticated encryption and nonce misuse, signature and key selection, password/KDF parameters, insecure entropy and timing. For inclusion an opened source had to describe at least the affected security mechanism and conditions, not just identify a CVE. Versions, fixed releases and effects are historical source claims, not a current SCA inventory. A "fixed" entry may be unknown, explicitly absent or a linked release rather than a range. Affected library paths require application-level reachability and effective configuration.

Deduplicated stable CVE/GHSA identifiers; the two Hono advisories concerning header algorithm fallback and the same fix are conservatively grouped. Different vulnerabilities in the same project are separate only when described as distinct failure paths, not separate technologies or independent root causes. Cases from C, Go, Rust and Java are explicitly transferable protocol/library mechanisms, not findings about PHP/Flutter. The direct Dart ecosystem case is `CVE-2026-34240`; Dart/Flutter coverage also uses package and platform documentation and synthetic inter-file cases, not invented CVEs. Browser-specific examples are less represented than Node.

One can derive common review checks from these cases: authenticated bytes must match consumed bytes; token purpose and key policy must be bound; nonce rules depend on mode and key; malformed/short tags and errors must fail closed; entropy and KDF arguments are security parameters with units; variable-time behavior is not by itself a demonstrated oracle. See the [separate leads and exclusions](leads.md).

Updated through the [maintenance prompt](../../../maintenance/security/cryptography-static-review/update-prompt.md). Installed skills use their [own documentation](../../../skills/security/cryptography-static-review/SKILL.md) instead of this repository-only corpus; external source URLs are provenance, not runtime requirements.

The 2026-12-29 update adds GHSA-v3vf-h8hh-9hjq, runtime-specific loss of text encoding before signing. See [synthetic scenarios](../../../maintenance/security/daily-review-2026-12-29-scenarios.md). No signature or payload executed.

The 2026-12-30 update adds CVE-2026-160917 (Net::SAML2, CPAN Security Group announcement dated December 28): actual signature coverage versus selected assertion after decryption, with structural and consumer proof requirements. See [synthetic scenarios](../../../maintenance/security/daily-review-2026-12-30-scenarios.md). No signature or payload executed.

The 2026-12-31 update adds CVE-2026-162148 (Needle) and CVE-2026-160289 (Mojolicious), distinct code paths sharing TLS option provenance loss across reused clients, and CVE-2026-159501 (CPython), authenticated transport upgrade with residual unauthenticated data. Source notices and linked fixes were read; no TLS session or attack executed. The signature/authenticated-context family includes transport authenticity/identity binding. See [synthetic scenarios](../../../maintenance/security/daily-review-2026-12-31-scenarios.md).
