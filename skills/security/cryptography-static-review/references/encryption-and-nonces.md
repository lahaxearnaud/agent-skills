# Encryption, integrity and nonces

## Start with the required property

CBC, CTR, CFB and OFB are confidentiality modes, not authenticity checks. For an untrusted ciphertext containing a security-relevant claim (expiry, scope, user, one-time flag, amount), an unpredictable IV and encryption alone do not ensure integrity. With CBC, changing the IV can change the first decrypted plaintext block; CTR and other stream constructions also permit controlled alteration. Do not claim ability to select exact fields unless format/offsets and actor capability support it. Even if decoding/validation rejects many mutations, prove it validates the required integrity rather than mere structure. A secret held only by server helps confidentiality but not necessarily integrity of unauthenticated ciphertext.

Check existing authenticated outer envelope or independent server-side immutable metadata: a CBC implementation under an independently verified, protocol-approved Encrypt-then-MAC covering exact IV, ciphertext and context with independent keys can be appropriate. Authenticate before decryption of externally mutable ciphertext, reject invalid tag, and use unambiguous length-framed data; do not propose custom protocol design when maintained authenticated encryption fits. TLS protecting one transport hop does not authenticate a ciphertext stored or delivered through an untrusted client.

## AEAD decision table

| Review question | Check |
| --- | --- |
| Algorithm | Actual effective cipher (AEAD vs legacy). Algorithm config controlled by trusted policy; unsupported format fails closed. |
| Nonce | Correct mode-specific length and unique per key; generated from suitable entropy or non-repeating counter with robust bounds/state. Don't demand secrecy. |
| Tag | Producer generates/persists/transmits required tag; consumer validates exact protocol-selected tag length (bytes vs bits) and checks it with matching nonce/key/AAD. Do not let untrusted envelope shorten it. |
| AAD | Security metadata interpreted outside encrypted plaintext must be authenticated or separately enforced: purpose, version, tenant, identifier, route where policy requires. Public constant AAD is not itself a defect; omitted AAD can be correct if no external data needs binding. |
| Success | Fail closed before any external use, including streaming output, logs, database changes, response or queue; check language-specific error/return semantics. |
| Rotation | Old key lookup only from allowed set; reject unknown KID, unknown mode or failed verification, no unauthenticated legacy fallback. |

For GCM, unique nonce per key is essential; random 96-bit nonces have a usage/collision budget, while a counter can work if key-specific uniqueness survives restarts, concurrency and relevant multi-node replication. XChaCha20-Poly1305's 192-bit nonce permits random generation as described by its API; still do not deliberately reuse. CBC/CFB IV requirements include unpredictability, not just a counter. CTR requires distinct counter blocks under a key across messages (check range/wrap, not only initial IV); OFB requires unique IVs. Deterministic/misuse-resistant schemes such as SIV have different contracts; do not automatically apply GCM rules to them. RSA encryption requires the correct padding/protocol (prefer reviewed OAEP where suitable; distinguish signature scheme); never equate encoding or raw public-key operations with encryption security.

## Error and processing boundaries

- PHP `openssl_decrypt` returns string or false; compare strict failure, allow genuine empty strings, and enforce tag length explicitly. Check real PHP/OpenSSL algorithm availability, configuration and return handling. Do not use partial output or fallback decoded original data.
- Node streaming `decipher.update()` may yield unauthenticated bytes. For AEAD, `final()` must succeed before trusting/outputting them; verify `setAuthTag`, AAD, configured length and mode-specific order. Buffer safely or use an authenticated record/stream protocol, not a partially trusted stream.
- Web Crypto decrypt promise must complete successfully before parsed claims are consumed. Failure must not lead to interpreting a different unsigned representation as trusted.
- Dart `SecretBox` includes nonce/ciphertext/MAC; preserve and validate the representation (including expected lengths); decrypt and catch authentication errors by rejecting. Review backend selection and native plugin responses; an absent or empty MAC is suspect for required AEAD but a deliberately different protocol must be evaluated on its own.

Do not assert an oracle merely due to differences in source branches: check repeated actor interaction, externally distinguishable responses/timing and stable key/context. Keep a structural authentication failure separate from ability to recover plaintext or keys.

Sources: [offline notes](offline-sources.md#encryption-primitives-and-envelope) and [case patterns](case-patterns.md).
