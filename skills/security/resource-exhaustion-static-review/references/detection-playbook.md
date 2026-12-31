# Detection playbook — resource-exhaustion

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

### expansion

**Decompression, parsing and allocation**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'gzinflate|gzdecode|ZipArchive|extractTo|Yaml::parse|json_decode|jsonDecode|JSON\.parse|arrayBuffer\(|Buffer\.concat|GZipCodec|ImageDecoder|imagecreatefrom|base64_decode' .
```

**Suspicious fragment (candidate):**
```text
$decoded = gzdecode($request->getContent());
if (strlen($decoded) > $limit) reject();
```

**Contrast / control to verify:**
```text
// incrementally decode with a cumulative output budget; abort before crossing it
```

**Deep trace and decision:** Map encoded bytes, expanded bytes/nodes, depth, width, pixel count/frame count and allocation timing. Limits after materialization cannot prevent that allocation. Inspect nested transforms, remote response inputs and native/JS/Flutter isolate decoding. Bound before expensive work; don't assume an exact amplification ratio without evidence.

See [technical detail](processing-and-complexity.md).

### complexity

**Unbounded loops, recursion and regex work**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'preg_match|preg_replace|new RegExp|RegExp\(|while\s*\(|for\s*\(|recursive|backtrack|retry|Promise\.all|Future\.wait|\.flatMap\(' .
```

**Suspicious fragment (candidate):**
```text
const regex = new RegExp(userPattern);
return regex.test(userText);
```

**Contrast / control to verify:**
```text
// fixed supported pattern or bounded/appropriate matcher; limit input/work before matching
```

**Deep trace and decision:** Find who controls pattern/subject, nesting, repeated scanning or progress. Derive cost from actual loops and implementation, not regex appearance alone. Review termination on error/empty reads and per-request/concurrent resource ownership. No benchmark or payload execution.

See [technical detail](processing-and-complexity.md).

### query

**Database, GraphQL and batch cardinality**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'setMaxResults|setFirstResult|findAll\(|getResult\(|fetchAll|limit\(|offset\(|pageSize|perPage|GraphQL|resolver|depthLimit|DataLoader|serialize\(|toList\(' .
```

**Suspicious fragment (candidate):**
```text
$qb->setMaxResults((int) $request->get('limit'));
```

**Contrast / control to verify:**
```text
$qb->setMaxResults(max(1, min($maxPageSize, (int) $request->get('limit'))));
```

**Deep trace and decision:** Trace rows scanned vs rows returned, count, sort, join multiplicity, relation loading and serialized response. Verify field/alias breadth, depth, total cost, input filters and batch length independently. Bound each stage; a LIMIT does not necessarily bound query work. Determine returned client effects separately.

See [technical detail](query-and-batch.md).

### shared

**Jobs, retries, locks, pools and shared caches**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'dispatch\(|MessageHandler|retry_strategy|max_retries|retry\(|setInterval|queue|acquire\(|release\(|lock|invalidateTags|purge|CacheItemPool|Promise\.all|Future\.wait|AbortController' .
```

**Suspicious fragment (candidate):**
```text
foreach ($ids as $id) { $bus->dispatch(new Work($id)); }
```

**Contrast / control to verify:**
```text
// enforce total batch and per-actor outstanding-work budget before dispatch
```

**Deep trace and decision:** Trace admission, fan-out × retries × downstream effects, failure queue, dedup and idempotence; bound concurrency and retention. Review lock release/finally, cancellation propagation, unique-key cardinality and cache invalidation fan-out. A timeout response need not stop underlying work.

See [technical detail](jobs-shared-state-and-quotas.md).

### quota

**Rate limits and paid effects**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'RateLimiter|consume\(|rate_limit|throttle|quota|otp|resend|resetPassword|sendSms|sendEmail|webhook|retry|billing|provider' .
```

**Suspicious fragment (candidate):**
```text
$sms->send($number, $otp);
$limiter->consume();
```

**Contrast / control to verify:**
```text
if (!$limiter->consume()->isAccepted()) reject();
$sms->send($number, $otp);
```

**Deep trace and decision:** Trace limiter identity (actor/recipient/tenant/global), trusted IP, shared atomic state, ordering and concurrency. Check rejected requests, repeated account creation, alternative endpoints and paid effect retries. Rate limit per request alone cannot bound work per request; show quota/cost effect and scope.

See [technical detail](jobs-shared-state-and-quotas.md).

### client

**Browser and Flutter client resource use**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Future\.wait|compute\(|Isolate\.run|ListView|List\.generate|\.toList\(|Image\.memory|jsonDecode|watch\(|computed\(|v-for|requestAnimationFrame|WebSocket' .
```

**Suspicious fragment (candidate):**
```text
final rows = jsonDecode(response.body) as List;
return Column(children: rows.map(buildRow).toList());
```

**Contrast / control to verify:**
```text
// bound remote response and page size; use lazy rendering for validated bounded records
```

**Deep trace and decision:** Trace remote actor/producer, response bounds, native decoding and UI/isolate allocation. Lazy rendering may not bound earlier JSON materialization; cancel work on unmount/dispose and bound subscriptions. Self-only local stress is not automatically a security finding.

See [technical detail](frameworks.md).

### upload-representations

**Size, count and admission limits across alternate request representations**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'UploadHandler|StreamReceiver|multipart/form-data|application/octet-stream|spring\.servlet\.multipart|maxPostSize|client_max_body_size|setMax(File|Request)Size|setMaxFiles|getInputStream\(|readAllBytes\(' .
```

**Suspicious fragment (candidate):**
```text
// synthetic handler; both formats accepted, multipart parser has limits
if (isMultipart(request)) return parseMultipartWithLimits(request);
return store(request.getInputStream()); // no cumulative byte cap
```

**Contrast / control to verify:**
```text
// synthetic: common server-side body guard and terminal failure before retention
if (!isMultipart(request)) return rejectUnsupportedMediaType();
return parseMultipartWithLimits(request);
```

**Deep trace and decision:** Locate alternate accepted formats, server parser dispatch, raw stream consumption and resource owner. Verify route reachability and whether each path actually enforces bytes before/during reading, plus file/count, concurrency and cleanup where applicable. Client defaults and a multipart-only configuration do not constrain an independently accepted raw request. Check common ingress caps on the exact upload URL and whether direct/backend paths bypass them. Unknown effective deployment bounds remain a candidate; do not infer actual outage. See [framework detail](frameworks.md#http-upload-branches-including-java--vaadin).

### imported-kdf-cost

**Untrusted verifier parameters and cumulative derivations**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'parseArgon2Hash|argon2|IDKey\(|password_verify\(|VerifyPassword|pbkdf2|scrypt|MemoryCost|TimeCost|parallelism|backup_codes|recovery.codes|importData' .
```

**Suspicious fragment (candidate):**
```text
// untrusted imported metadata; no parameter or total-attempt budget
params = parseEncodedVerifier(backup.passwordHash);
return verifyPasswordWithArgon2(candidatePassword, params);
```

**Contrast / control to verify:**
```text
// cap metadata and count before parsing; validate approved KDF profile
params = parseBoundedVerifier(backup.passwordHash);
if (!allowedArgon2Profile(params)) return reject();
return verifyWithSharedWorkBudget(candidatePassword, params);
```

**Deep trace and decision:** Trace imported/restored encoded verifier or envelope into parser and exact KDF call, including native/high-level verification wrappers and recovery-code loops. Record actual controllable cost units, integer width and conversion, library guard/profile limits and order before derivation. Check cumulative verification count, concurrent memory/CPU, early rejection and worker failure scope. A small archive or wrong-password response does not imply bounded work; server-created fixed-cost hashes and effective pre-derivation/aggregate guards are controls. Candidate when provenance, library limits or downstream resource scope is unknown.

See [technical detail](processing-and-complexity.md#declared-cryptographic-verification-cost).

### peer-induced-reset-accounting

**Peer-induced terminal errors and resource churn**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'RST_STREAM|localReset|resetStream|FrameLimitController|rapid.?reset|MAX_CONCURRENT_STREAMS|acceptLocalReset|H2Stream|streamReset|streamLimit|cancelStream|releaseStream|GOAWAY' .
```

**Suspicious fragment (candidate):**
```text
// peer-originated streams share worker capacity
onPeerReset(stream) { chargeResetBudget(); releaseStream(stream); }
onPeerValidationFailure(stream) { localReset(stream); releaseStream(stream); }
```

**Contrast / control to verify:**
```text
// account for peer-attributable failures while preserving independent local cancellation
if (peerCausedFault && livePeerStream) chargeSharedWorkBudgetOrClose();
localReset(stream);
```

**Deep trace and decision:** Trace stream creation, scheduling and initialization cost; enumerate peer-requested cancellation and peer-attributable local error/reset paths, including decoding errors summarized under a generic internal error. Confirm same connection budget, charge once before further progress, closure/backpressure upon exhaustion, and that resets free capacity for subsequent work. Distinguish trusted application cancellation, local concurrency refusal, closed/unrelated streams and normal long-lived completion. A concurrent-stream limit is not a cumulative request/processing limit. Prove actual repeated expensive work and missing independent admission; no claim of measured saturation.

See [technical detail](jobs-shared-state-and-quotas.md#peer-induced-terminal-event-accounting).

### certificate-chain-work

**Cumulative certificate and key verification work**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'verifyCertificateChain|verifyCertChain|checkServerTrusted|checkClientTrusted|X509_verify_cert|certificateChain|CertificatePath|CertPathValidator|publicKey\.e|bitLength\(|nameConstraints|verifySignature|issuerCertificate' .
```

**Suspicious fragment (candidate):**
```text
// remote chain is not trusted yet; only per-key size checked
for (cert of certificateChain) {
    enforcePerKeyBounds(cert.publicKey);
    verifySignature(cert, nextIssuer(cert));
}
```

**Contrast / control to verify:**
```text
// bounds checked before expensive operations and shared admission
reserveBoundedChainWork(certificateChain, trustedLimits);
verifyCertificateChain(certificateChain);
```

**Deep trace and decision:** Trace peer/record-supplied chains into parsing, issuer lookup and per-certificate signature checks before trust anchor resolution. Bound bytes, count, candidate issuer paths (where relevant), parsed key parameters and aggregate verification cost, not solely modulus size or per-signature bounds. Inspect name-constraint matching counts and nested attribute lengths as separate work; bound concurrency and synchronous shared-runtime occupancy. Correct rejection after expensive validation is not a resource guard. Trusted fixed chains, effective pre-checks and aggregate budgets can block mechanism; unknown library/provider or workload reachability is incomplete.

See [technical detail](processing-and-complexity.md#certificate-chain-verification-work).

### numeric-path-expansion

**Numeric path segments driving dense allocation or sparse-range work before validation**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'setNestedProperty|parseDotNotation|parsePath|arrayIndex|MAX_ARRAY_INDEX|maxIndex|new Array\(|\.length\s*=|while\s*\([^)]*\.length\s*<=|\.fill\(|\[\s*index\s*\]\s*=|List\.filled|array_fill' .
```

**Suspicious fragment (candidate):**
```text
// untrusted labels parsed into a tree before schema validation
for (const [path, value] of entries) setNestedProperty(tree, parsePath(path), value);
while (array.length <= index) array.push(null);
validateBlueprint(tree);
```

**Contrast / control to verify:**
```text
const segments = validateAndBoundEverySegment(path, schema, sharedBudget);
setNestedPropertyBounded(tree, segments, value, sharedBudget);
```

**Deep trace and decision:** Trace numeric keys/indices/declared positions from small encoded input through parsing, integer conversion (sign, representability, overflow), normalization, type selection, array padding/assignment and subsequent traversal/serialization. Establish whether allocation or iteration follows numeric span versus actual populated entries. Dense padding can immediately consume CPU/memory, sparse assignment alone may not; inspect later materializers and range loops before claiming an effect. Schema validation after constructing the tree and caps on request bytes or entry count do not bound an index-driven loop. Check per-segment bounds, depth, cumulative allocated slots and work across entries/requests, and actual shared resource. Apply checks before materialization, reject invalid segments rather than silently accepting expensive reconstruction. A bounded builder or sparse map with consumers that enumerate only actual entries and independent aggregate limits is a counterexample. Unknown parser/consumer/limits are candidates; not automatically prototype pollution or server-wide failure.

See [technical detail](processing-and-complexity.md#numeric-path-expansion).
