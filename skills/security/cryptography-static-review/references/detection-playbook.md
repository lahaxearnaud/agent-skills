# Detection playbook — cryptography

Use this file as a read-only discovery and evidence guide, not a scanner or a vulnerability verdict. The examples below are **synthetic, deliberately incomplete code fragments**; comments describe required controls, not drop-in fixes. They assume attacker influence only where stated. Compare exact framework versions, effective configuration and runtime/consumer. Existing family references are the technical basis; no new public case verification is implied.

## Pass 1 — fast inventory

1. Map target stacks, entry points, executable contexts, trust boundaries, dependency versions, relevant manifests/config and library consumer contracts. Begin with the changed code for a diff review, but follow affected callers/consumers beyond the diff.
2. Run only the focused family searches below for relevant surfaces, then expand with project-specific wrapper names, call sites and symbol/import searches. Search from both input sources and dangerous operations. Prefer a filename-only first pass for sensitive code. The commands below use Rust-regex-compatible `rg` syntax; paths and exclusions are examples.
3. Group hits by root cause/flow, rank externally controlled input plus reachable high-privilege/data-sensitive effects or missing controls ahead of isolated keyword hits; retain unresolved plausible paths. Record searched families and paths. No fixed hit count or time cap establishes safety.

Example read-only preflight (do not read actual secret values):

```bash
rg --files --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**'
```

Searches use `-l` (filenames only); narrow to relevant files, then use `rg -n -o -i 'TERM' path/to/file` to print matched tokens and line numbers. Avoid dumping secrets or sensitive lines; inspect only necessary context locally and redact findings. With no `rg`, use an IDE index or `grep -Eilr` with equivalent scope/exclusions; regex dialect may differ. `rg` respects ignore rules; explicitly include relevant ignored dependency, generated, native, build and deployment evidence when material and allowed, without broad `--no-ignore` scans of secret files. Do not execute audited code.

## Pass 2 — establish or reject hypotheses

For every relevant candidate, collect file:line evidence for actor/input or violated requirement → source/producer → transformations and wrappers → actual operation/consumer → effective guard and ordering → supported effect/impact. Trace both directions; use field aliases, interface implementations, dependency injection config, callback/event registrations, generated definitions and storage writers/readers. Check runtime/target-specific branches, alternatives, fallback/catch, authorization/config precedence, async ordering and concurrency when relevant. Compare a safe sibling route or implementation, then look for variants with the same helper or policy but missing controls. For libraries, identify the API contract and concrete misuse or faulty primitive separately from unknown downstream exposure.

Establish whether the guard dominates **every** relevant sink, checks the same representation and authority that is consumed, fails closed, and remains effective after subsequent transformation. Keep the existing skill's verdict vocabulary: an established static finding needs all material links; an incomplete candidate identifies the exact missing source/version/configuration/consumer; a not-established path records the specific guard or absence of relevant flow. No live probes or exploit attempts. Inventory unexamined areas and skipped files; do not treat negative grep as negative security evidence.

## Mechanism recipes

Use one recipe as a seed, not as the only regex to run. On large repositories, replace the final `.` with a relevant controller/service/component/plugin/workflow directory first. Broad tokens (loops, assignments, equality, generic `request`, `await`, `run:`) are second-pass anchors: narrow to files already associated with the relevant feature or operation before using them. Prefer exact API names and configuration keys for initial discovery; do not dump every generic match into the agent context. The suspicious example needs the actor, consumer and preconditions in the trace; the control example is a counterexample only if its stated assumptions hold. See [case-to-search mapping](case-discovery-index.md) for historical analogues and case-specific pivots.

### enc

**Unauthenticated encryption / envelope integrity**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'openssl_(encrypt|decrypt)|AES[-_ ]?CBC|AES[-_ ]?CTR|create(Cipher|Decipher)iv|CryptoJS|Mac\.empty|SecretBox|hash_hmac|sodium_crypto_' .
```

**Suspicious fragment (candidate):**
```text
$plaintext = openssl_decrypt($ciphertext, 'aes-256-cbc', $key, 0, $iv);
$claims = json_decode($plaintext, true);
```

**Contrast / control to verify:**
```text
// authenticate the entire envelope (IV, ciphertext, context) before decryption
// or use AEAD and reject authentication failure before parsing
```

**Deep trace and decision:** Trace all producer/consumer bytes, IV, ciphertext, version, expiry, identity, AAD and MAC; verify integrity rather than random IV. Identify attacker-changeable envelope, whether decrypted values drive one-time/remember-me authority, alternate legacy formats and error branches; do not infer a meaningful modification without consumer evidence.

See [technical detail](encryption-and-nonces.md).

### nonce

**Nonce reuse, tags and streaming**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'aes[-_ ]?gcm|AesGcm|ChaCha20|nonce|authTagLength|getAuthTag|setAuthTag|setAAD|random_bytes|randomBytes|randomInt|GCMBlockCipher' .
```

**Suspicious fragment (candidate):**
```text
const cipher = createCipheriv('aes-256-gcm', key, fixedNonce);
```

**Contrast / control to verify:**
```text
const cipher = createCipheriv('aes-256-gcm', key, freshNonce);
// enforce nonce uniqueness per key, expected tag and AAD
```

**Deep trace and decision:** Follow nonce construction and key identity across workers, key rotation, retries, restarts and concurrency. Check actual mode, tag length and verifier return contract. Streaming output must remain quarantined until final authentication; show repeated encryption under same key before reporting reuse.

See [technical detail](encryption-and-nonces.md).

### sign

**Signature/MAC context, keys and parser disagreement**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'hash_hmac|hash_equals|openssl_verify|SignatureHasher|UriSigner|jwt\.decode|jwt\.verify|jwtVerify|createRemoteJWKSet|jku|kid|algorithms|subtle\.verify|JsonWebSignature' .
```

**Suspicious fragment (candidate):**
```text
if (openssl_verify($bytes, $signature, $key)) { grant($claims); }
```

**Contrast / control to verify:**
```text
if (openssl_verify($bytes, $signature, $key, $algorithm) !== 1) { reject(); }
// grant only claims derived from verified bytes
```

**Deep trace and decision:** Compare canonical signed representation against downstream PHP/query/JSON parsing, duplicate keys, type coercion and unsigned fields; verify key and algorithm allowlist, issuer/audience/purpose, signature result and async await. Trace fail-open catch/fallback and trusted key lookup independent of unverified headers. Distinguish replay workflow from signature failure.

See [technical detail](signatures-and-keys.md).

### random

**Predictable credentials and randomness**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'mt_rand|uniqid|Math\.random|Random\(|Random\.secure|random_bytes|random_int|randomBytes|getRandomValues|SecureRandom|otp|resetToken|remember_me' .
```

**Suspicious fragment (candidate):**
```text
$reset = uniqid();
```

**Contrast / control to verify:**
```text
$reset = bin2hex(random_bytes(32));
```

**Deep trace and decision:** Identify required entropy and attacker observation, issued token length/encoding, storage, expiry and rate limits. Inspect seeded/fallback generators and platform-specific Dart implementation; distinguish public correlation IDs from credentials. Strong entropy does not solve reuse or missing authorization.

See [technical detail](entropy-passwords-and-side-channels.md).

### pw

**Passwords, KDF and key material**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'md5\(|sha1\(|hash\(|password_hash|password_verify|password_needs_rehash|hash_pbkdf2|PBKDF2|bcrypt|argon2|scrypt|SecretKey|String\.fromEnvironment|APP_SECRET' .
```

**Suspicious fragment (candidate):**
```text
$stored = hash('sha256', $password);
```

**Contrast / control to verify:**
```text
$stored = password_hash($password, PASSWORD_DEFAULT);
```

**Deep trace and decision:** Classify password vs uniformly random token/checksum. Trace verifier, salt, work parameters and migration/rehash; check password truncation/encoding and resource caps. For key derivation trace source entropy, purpose separation, lifetime, client bundle and storage; report no actual secret values.

See [technical detail](entropy-passwords-and-side-channels.md).

### timing

**Timing, error and verification ordering**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'hash_equals|timingSafeEqual|===|password_verify|decrypt\(|verify\(|catch|padding|signature|InvalidToken|MacAlgorithm' .
```

**Suspicious fragment (candidate):**
```text
if ($computedMac === $providedMac) { accept(); }
```

**Contrast / control to verify:**
```text
if (hash_equals($computedMac, $providedMac)) { accept(); }
```

**Deep trace and decision:** Narrow equality hits to secret-derived data, inspect lengths, early exits, exception classes, logging and response behavior. Determine repeated queries for a stable secret and observable signal; report variable-time comparison separately from a demonstrated remotely exploitable oracle. No timing probes.

See [technical detail](entropy-passwords-and-side-channels.md).

### runtime-signature-encoding

**Runtime-specific text-to-byte signing and verification**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'ed25519\.(sign|verify)|messageToNativeBuffer|TextEncoder|charCodeAt\(|Uint8Array|ByteBuffer|Buffer\.from|Buffer\.isBuffer|typeof\s+Buffer|encoding\s*:\s*["]?utf8|subtle\.(sign|verify)' .
```

**Suspicious fragment (candidate):**
```text
// text selected for approval is a string; verify actual browser conversion
signature = ed25519.sign({message: approvedText, encoding: "utf8", privateKey});
```

**Contrast / control to verify:**
```text
// canonical validated text is approved and exact bytes signed and verified
bytes = new TextEncoder().encode(approvedCanonicalText);
signature = signExactBytes(bytes, privateKey);
```

**Deep trace and decision:** Follow visible/approved structured text to actual bytes at signing and verification, not the encoding label. Inspect branch selection (Node Buffer vs no-Buffer/browser/Flutter Web JS interop, polyfills and bundler), wrappers that ignore encoding, code-unit iteration/narrowing and normalization or lone-surrogate policy. Require a security-relevant non-injective or divergent representation in reachable input domain and actual signature reliance; distinguish integrity ambiguity from compatibility-only rejection or unknown consumer impact. Explicit strict canonical encoding and same authenticated semantics, verified ASCII-only domain or affected string branch unreachable are counterexamples for this mechanism. Do not infer private-key theft or a broken Ed25519 primitive.

See [technical detail](signatures-and-keys.md#runtime-signature-encoding).

### structured-signature-binding

**Structured XML signature: reference, authenticated node and consuming protocol role**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'SAMLResponse|EncryptedAssertion|EncryptedData|XMLSignature|XMLSecurityDSig|SignatureReference|Reference\s+URI|verifyAnySignature|verifySignature|verifyExpectedReference|verifyDocument|new_from_xml|selectAssertion|selectTopLevelAssertion|signedNode|verifiedNode|xmlsec|canonicaliz' .
```

**Suspicious fragment (candidate):**
```text
assertion = selectTopLevelAssertion(decryptSections(response));
if hasReference(assertion.id) && verifyAnySignatureInSubtree(assertion, trustedKey):
    return login(assertion.subject);
```

**Contrast / control to verify:**
```text
assertion = selectOnlyExpectedProtocolNode(decryptedResponse);
verifiedNode = verifyExpectedReferenceAndReturnAuthenticatedNode(assertion, trustedKey);
require uniqueIDsAndAllowedStructure() && sameNode(verifiedNode, assertion);
return login(verifiedNode.subject);
```

**Deep trace and decision:** Identify the protocol's required signed object or allowed signed ancestor and structural position. Trace schema checks, unique ID resolution, signature/reference selection, canonicalization/transforms, actual cryptographic result, decrypt/parse/reselect branches and exact claims consumed. Require proof that a valid verification result can authenticate a different node or coverage than the one the application trusts, with attacker control and a relying effect. A valid signature elsewhere, an ID reference, or encryption alone does not prove authenticity of the selected assertion. A correctly authenticated response covering the exact selected assertion may be valid even without a separate assertion signature. Enforce the binding after transformations; verify library contract rather than assuming every Boolean verifier is unsafe. Missing reference resolution, encryption configuration or consumer is a candidate; report library weakness separately from unknown application login impact.

See [technical detail](signatures-and-keys.md#structured-signature-binding).

### tls-policy-isolation

**TLS trust and client credential isolation across reused transport objects**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'rejectUnauthorized|checkServerIdentity|SSL_verify_mode|tls_options|verify_peer|verify_host|CURLOPT_SSL_VERIFY|badCertificateCallback|https\.Agent|sslContext|SSLContext|createSecureContext|agent\.options|verifyPeer|insecure\s*[:=(]|verify\s*=\s*False' .
```

**Suspicious fragment (candidate):**
```text
sharedAgent.options.verifyPeer = diagnosticOptions.verifyPeer;
connect(diagnosticHost, sharedAgent);
// later account request requires authenticated TLS; same object retains option
connect(accountHost, sharedAgent);
```

**Contrast / control to verify:**
```text
diagnosticAgent = isolatedAgent(diagnosticPolicy);
accountAgent = isolatedAgent(requiredAccountTrustPolicy);
connect(accountHost, accountAgent);
```

**Deep trace and decision:** Locate request-scoped TLS options, mutable client/default objects, transport and pool/session construction, then trace at least two calls with different expected policy or target. Resolve actual aliases/copies, option precedence and which attributes are used at handshake, hostname checking, reuse/resumption and credential selection. Identify persistence across later requests, stale state when a flag is reset, and concurrency if shared objects can be mutated together. A secure-looking later flag or an HTTPS URL does not establish effective trust. Require an effective weaker verification policy or unintended client-auth credential, a reachable request requiring stronger guarantees, and distinguish faulty library contract from conditional interception/exposure. Isolated objects and connections scoped to trust policy and destination, with explicit fail-closed verification and no shared mutable options, can close this path. An intentional isolated test exception or private trust anchor alone is not a finding; client authentication does not imply export of a private key.

See [technical detail](signatures-and-keys.md#tls-policy-isolation).

### tls-upgrade-buffer-provenance

**Protocol upgrade: pre-authentication buffers versus verified TLS records**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'start_tls|startTLS|STARTTLS|upgradeToTLS|upgradeToTls|StreamReader|StreamWriter|bufferedReader|setTransport|switchTransport|upgradeWithBoundaryGuard|tls\.connect|SSLProtocol' .
```

**Suspicious fragment (candidate):**
```text
reader = bufferedReader(plainTransport);
readUpgradeResponse(reader); // unread plaintext may remain
await writer.start_tls(trustedContext);
reader.setTransport(writer.transport); // retains prior data
consumeAuthenticatedRecord(reader.readRecord());
```

**Contrast / control to verify:**
```text
readUpgradeResponse(reader);
await upgradeWithBoundaryGuard(reader, writer, trustedContext); // reject residual plaintext and enforce transition
consumeAuthenticatedRecord(reader.readRecord());
```

**Deep trace and decision:** Map actual bytes accepted before and after the security transition. Inspect buffered writers/readers, parser read-ahead, protocol callbacks, paused/restarted reading, outstanding reads, transport replacement and error paths. A valid TLS handshake authenticates new protected records, not arbitrary bytes already in application buffers. Verify exact API/version semantics for client/server paths and what happens to residual input, including bytes arriving during the transition. A guard must prevent pre-upgrade data from reaching a post-upgrade trusted consumer; reject ambiguous pending plaintext and abort on failed handshake, or use protocol-correct handover into the authenticated record layer. Require actor influence over pre-authentication bytes, retained unauthenticated data and a relying consumer; separate library integrity failure and actual application effects. A connection established entirely over TLS or a correctly isolated verified-data stream is a counterexample. Do not equate every STARTTLS protocol with a vulnerability or assume that simply clearing a buffer is race-safe.

See [technical detail](signatures-and-keys.md#tls-upgrade-buffer-provenance).
