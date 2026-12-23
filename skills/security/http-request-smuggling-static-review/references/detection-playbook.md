# Detection playbook — HTTP request smuggling

Use this file as a read-only discovery and evidence guide, not a scanner or a vulnerability verdict. The examples below are **synthetic, deliberately incomplete code fragments**; comments describe required controls, not drop-in fixes. They assume attacker influence only where stated. Compare exact framework versions, effective configuration and runtime/consumer. Source notes and protocol contracts are the technical basis. No public exploitation was reproduced.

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

### topology

**Effective HTTP hop, protocol and forwarding configuration**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'proxy_pass|proxy_http_version|proxy_request_buffering|fastcgi_pass|backend|http-proxy|rewrites|HttpClient|keepalive|insecureHTTPParser|llhttp|pingora|netty-codec-http' .
```

**Suspicious fragment (candidate):**
```text
// gateway route: forwards incoming headers and body through http-proxy; backend config missing
```

**Contrast / control to verify:**
```text
// versioned ingress/origin configs prove strict admission, one coherent frame, no bypass
```

**Deep trace and decision:** Map actual enabled routes, protocol and version per leg and connection pool ownership. Narrow generic backend/keepalive terms to deployed config/adapter paths. Config names are not vulnerabilities; absent proxy evidence means topology incomplete.

See [technical detail](topology-and-evidence.md).

### framing

**Content length, transfer coding and complete ordered fields**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Content-Length|Transfer-Encoding|CONTENT_LENGTH|TRANSFER_ENCODING|content_length|transfer_encoding|chunked|rawHeaders|parseChunk|parseContentLength|joinDuplicateHeaders' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: parser returns an empty body when duplicate Transfer-Encoding fields occur
```

**Contrast / control to verify:**
```text
// parser checks all raw field lines, rejects ambiguous framing, closes socket on invalid message
```

**Deep trace and decision:** Inspect raw multiplicity before conversion to a map, length decimal/overflow and actual octets, ordered codings, complete chunks/trailers, protocol version. Establish any differing interpretation or state defect; distinguish valid identical lengths normalized by contract and ordinary chunked messages from unsafe ambiguity. Do not generate wire samples.

See [technical detail](protocol-contracts.md#request-framing-and-field-identity).

### header-identity

**Header lookup correctness and field parsing**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'fnv|FNV1A|headerHash|header_hash|hashHeader|well.known.header|tokenizeHeader|parseHeader|strcasecmp|obs.fold|rawHeaders|validateHeader' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: if headerHash(name) == knownHash && length matches, classify as known field
```

**Contrast / control to verify:**
```text
// hash is only a prefilter; compare the complete normalized field name before semantic classification
```

**Deep trace and decision:** Trace name→token lookup→framing/policy dispatch; check actual equality on every fast path, whitespace/field-name validation and lossy joins. A hash table with equality checks is not the defect. Do not calculate collisions or produce exploit strings.

See [technical detail](protocol-contracts.md#request-framing-and-field-identity).

### serialization

**Outbound serializer, body rewrite and generated framing**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Content-Length|Transfer-Encoding|setdefault\(|setHeader\(|set_header|proxy_set_header|Request\._prepare|http-proxy|rewrites|bodyParser|request\.headers' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: copy all request.headers; default Content-Length from transformed body independently
```

**Contrast / control to verify:**
```text
// allowlist end-to-end headers; serializer validates exact body and selects one framing
```

**Deep trace and decision:** Trace forwarded header set and body through streaming/buffering/dechunking/rewrites and method branches; compare actual outbound bytes/length with parser contract. Check generated defaults after manual overrides and protocol negotiated by client. An ambiguous outbound primitive is not full downstream exploitability absent consumer evidence.

See [technical detail](protocol-contracts.md#request-framing-and-field-identity).

### translation

**Protocol conversion and text serialization**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HTTP/2|HTTP/1\.1|:authority|:method|:path|END_STREAM|DataReceived|h2\.connection|Http2|http2|HPACK|Transfer-Encoding|validateHeader' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: HTTP/2 header map and unchecked values copied into a textual HTTP/1.1 writer
```

**Contrast / control to verify:**
```text
// validate frame/stream/fields and authority; reconstruct one H1 request through strict serializer
```

**Deep trace and decision:** Check H2 field validation, length-vs-DATA, forbidden fields, exact H1 serialization (names/values/control delimiters), Host/authority coherence and stable routing. Distinguish invalid fields that never reach a translator. H2 end-to-end is not proof an unrelated H1 path exists; H3 needs separate verified contract.

See [technical detail](protocol-contracts.md#translation-and-upgrades).

### lifecycle

**Early rejection, buffer lifetime and connection reuse**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HttpObjectAggregator|HttpExpectationFailedEvent|closeOnExpectationFailed|Expect|100-continue|cache.hit|cache_hit|keepalive|keepAlive|drain\(|discardBody|reset\(|release\(|pool\.release|readAllBytes' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: cache_hit sends final response; reset parser; reuse connection without consuming body
```

**Contrast / control to verify:**
```text
// reject and close actual connection on incomplete body, or discard bounded original frame through end before reuse
```

**Deep trace and decision:** Follow cache hit, auth/size/method/error, expectation events, timeouts, resets, delayed/cancelled data and both socket owners. Establish actual unread bytes can reach another parser state (not simply a handler ignoring a body already drained by its server). Verify exact affected versions and residual delayed-body conditions.

See [technical detail](protocol-contracts.md#lifecycle-and-correspondence).

### upgrade

**Upgrade and tunnel state transitions**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Upgrade|CONNECT|Switching.Protocols|upgrade\(|onUpgrade|on_upgrade|upgradeRequest|hijack\(|tunnel|switchProtocol' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: on receiving Upgrade, tunnel immediately before peer acceptance
```

**Contrast / control to verify:**
```text
// keep HTTP state until verified successful switch response; abort or close on rejection
```

**Deep trace and decision:** Trace transition guards and buffering for both directions; verify handshake/response and failed-response behavior. A supported upgrade on agreed protocol, with boundaries preserved, is not a smuggling defect. Do not assume all CONNECT semantics or protocol versions identical.

See [technical detail](protocol-contracts.md#translation-and-upgrades).

### response

**Response association and pooled upstream connection safety**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HEAD|CONNECT|statusCode|status_code|responseQueue|response_queue|inflight|pendingResponse|keepAlive|keepalive|pool\.release|Content-Length' .
```

**Suspicious fragment (candidate):**
```text
// pseudocode: pool.release(connection) when response headers arrive but framed body not complete
```

**Contrast / control to verify:**
```text
// check final response and message completion, discard extra data and close on invalid framing
```

**Deep trace and decision:** Compare request method/status and actual response parser, queue/stream association, terminal close, cache insertion and scope of reuse. Check bodyless response rules and interim responses without assuming every length header implies body. No cross-user leakage claim without actual shared association and consumer evidence.

See [technical detail](protocol-contracts.md#lifecycle-and-correspondence).
