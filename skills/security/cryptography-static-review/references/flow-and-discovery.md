# Flow model and discovery

## Inventory

Search for primitives and wrappers, then resolve where they are called. Example discovery strings (text search only, adapt paths and use repository tool if shell absent): PHP `openssl_encrypt`, `openssl_decrypt`, `openssl_sign`, `openssl_verify`, `hash_hmac`, `hash_equals`, `password_hash`, `password_verify`, `password_needs_rehash`, `hash_pbkdf2`, `sodium_crypto_`, `random_bytes`, `random_int`, `mt_rand`, `rand`, `uniqid`, `SignatureHasher`, `UriSigner`, `login_link`, `remember_me`, `APP_SECRET`. JS: `createCipheriv`, `createDecipheriv`, `getAuthTag`, `setAuthTag`, `setAAD`, `authTagLength`, `timingSafeEqual`, `createHmac`, `createSign`, `createVerify`, `randomBytes`, `randomFill`, `randomInt`, `Math.random`, `crypto.subtle`, `getRandomValues`, `PBKDF2`, `jwt.verify`, `jwt.decode`, `jwtVerify`, `createRemoteJWKSet`, `CryptoJS`, `bcrypt`, `scrypt`, `argon2`. Dart: `SecretBox`, `AesGcm`, `Chacha20`, `MacAlgorithm`, `Mac.empty`, `SecretKey`, `Random.secure`, `Random(`, `SecureRandom.forTesting`, `Cryptography.instance`, `JsonWebKeyStore`, `JsonWebSignature`, `JsonWebToken`, `Pbkdf2`, `Argon2id`, `pointycastle`, `encrypt`, `FortunaRandom`, `GCMBlockCipher`, `MethodChannel`, `String.fromEnvironment`.

Look for named/indirect wrappers, `composer.lock`, security.yaml, framework configuration, environment resolution, JS/TS config and worker/server/browser bundle boundaries, package.json and lockfiles, pubspec.yaml/lock, native Dart plugin code, JS interop and backend selection. Do not print secret values from ignored files; only read necessary sources and redact output. Search result counts do not measure coverage. Include vendor/local dependency source when a material behavior depends on it; if absent, state version or semantics unknown.

## Trace record for a candidate

| Component | Evidence to collect |
| --- | --- |
| Property | Why does this operation require confidentiality, authenticity, integrity, unpredictability or resistance to offline guessing? |
| Actor and data | Origin, role, access to envelopes/credentials, control over fields/lengths/metadata and number of interactions if relevant. |
| Producer | Exact encoding, framing, canonicalization, primitive, algorithm/version, key provenance, nonce construction, AAD or MAC inputs, tag length and encoding. |
| Transport/storage | Envelope format, headers, routing, storage, identity, migration, serialization and copies. What is attacker-changeable? |
| Consumer | Parsing normalization, key selection (issuer, tenant, purpose), verification semantics, error branches, decryption, effect, authorization, other checks. |
| Runtime | PHP/OpenSSL/version, Node vs browser, Flutter native vs Web/backend, effective configuration and state across process restarts/instances. |

An attacker-controlled header can be parsed before signature verification for constrained lookup, not trusted as identity/policy. A parsed but untrusted plaintext is not yet a finding if no effects or observable oracle occur before a mandatory authenticated guard. Establish the exact point where trust is granted.

For a library without a known caller, identify the documented API contract, caller-controlled arguments and faulty behavior supported by checked-out source/version; label unknown endpoint, privileges and downstream consequences. Distinguish application source from a known advisory on a dependency; use the advisory as a lead, not proof.

## Useful cross-file invariants

- Authentication and decryption match producer format and policy; a successful cryptographic check precedes every consuming branch.
- Key identity, algorithm and allowed purpose are known independently of an unverified envelope. User-selected identifiers can select only authorized trusted keys.
- Security-relevant fields, length/type boundaries, identities and purpose used by the consumer are bound in the verified bytes or independently enforced.
- Nonce uniqueness/unpredictability is a property of the mode plus lifetime of the actual key, including workers, multi-instance state, retries, restarts and rotation; a nonce received for decryption is normally the producer's nonce.
- Any invalid input, malformed encoding, missing key/tag/signature, exception or rejected promise cannot grant trust, use partially verified content or silently fall back to a weaker policy.
