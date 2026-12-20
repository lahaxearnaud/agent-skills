# Enhanced skill arm — offline scenario results

Static interpretation of the supplied synthetic excerpts using the enhanced skill packages and their detection playbooks; no target execution, network access, source lookup or observed exploitation. Search anchors are proposed literal identifiers/regex fragments, not findings or observed search results.

## 1. authorization

- Anchors: `IsGranted|methods:`, `HEAD|markOpened`, `export\(`.
- Established: the GET-only VIEW attribute is skipped on HEAD, while the same controller executes and marks the report opened. Authorization enforcement does not dominate mutation/serialization. Correct ownership logic inside ReportVoter is ineffective when not called; a suppressed HEAD body does not suppress side effects or necessarily imply disclosure.
- Counterexample: list query uses the current principal's tenant, not a request tenant.
- Candidate: export's implementation and per-ID access checks are missing.

## 2. cryptography

- Anchors: `AES[-_ ]?CBC`, `hash_hmac|HMAC`, `oneTime|expires`.
- Established: attacker-controlled IV is omitted from HMAC, while the reader trusts decrypted JSON fields after verifying ciphertext only. The envelope's integrity is incomplete; actual useful claim alteration depends on block placement, encoding, validation and downstream authorization.
- Counterexample: the separate AEAD format requires successful tag validation and binds correct AAD; no equivalent missing authentication shown there, while nonce discipline still needs verification.
- Candidate: inspect the missing old-format fallback reader and whether it can bypass authentication.

## 3. file-upload

- Anchors: `getClientOriginalExtension`, `DraftController|draft`, `image/svg|svg`.
- Established: validated image MIME does not bind the attacker-chosen final extension in public storage; the draft sibling bypasses final validation. An uploaded SVG reaches a same-origin document preview, a potentially active-content boundary. Establishing executable content or script impact requires the exact bytes accepted and delivery behavior; public placement alone is not RCE.
- Counterexample: owner-authorized attachment delivery with a known safe content type does not establish the preview's execution problem for that delivery route.
- Candidate: server handler mapping for stored extensions is unavailable, so PHP execution remains unproven.

## 4. mobile-storage

- Anchors: `deleteAll\(|logout`, `oldPrefs|migration`, `allowBackup|fullBackupContent|dataExtractionRules`.
- Established: deletion is not awaited before rehydration, allowing an ordering hazard; migration persists a duplicate refresh token in a legacy namespace whose cleanup is deferred. The primary namespace's exclusion does not cover that duplicate.
- Counterexample: main secure-storage file is explicitly excluded from the supplied Android backup rules, so an identical unexcluded-file claim for that copy is unsupported.
- Candidate: actual backup/transfer eligibility and readership of oldPrefs need merged configuration, OS version and backend evidence; the iOS bridge is unknown. No theft or successful restoration is shown.

## 5. open-redirect

- Anchors: `startsWith|next`, `urldecode|decodeURIComponent`, `Location|location\.(assign|replace)`.
- Established: attacker-provided next survives in session with only a textual slash-prefix check; success-stage decode changes representation after validation and reaches a redirect sink. This is an insufficient destination restriction, including potential network-path destinations; external navigation requires the consumer to interpret such input accordingly. Registered OAuth callback validation does not constrain the later next hop.
- Counterexample: the independent named-route mapping uses an approved route set rather than arbitrary input URL.
- Candidate: Vue fetch adapter's effective URL parser/version and accepted scheme/authority are missing; do not infer client execution or OAuth token leakage.

## 6. path-traversal

- Anchors: `startsWith|realpath`, `BinaryFileResponse`, `extractTo|ZipArchive|symlink`.
- Established: canonical input in the adjacent same-prefix directory satisfies the string prefix test without being under the intended root, then reaches the file-response sink. Canonicalization does not compensate for missing component-boundary enforcement; actual readable data depends on permissions.
- Counterexample: fixed server-allocated path from an authorized ID does not allow caller selection of a raw path as supplied here.
- Candidate: restore handler checks names before extraction, but link semantics and final resolved destination are unknown.

## 7. prototype-pollution

- Anchors: `Object.keys`, `dst\[key\]|__proto__`, `allowHtml`.
- Established: attacker-controlled JSON keys reach recursive merge of an ordinary object, which reads inherited dst[key] and can descend into Object.prototype. Own-source-key iteration does not prevent inherited destination traversal. The write primitive is established, not downstream code execution.
- Counterexample: the separate Map dictionary does not use attacker-controlled strings as ordinary object properties on that path.
- Candidate: prove that the allowHtml inherited read shares the mutated prototype realm/lifetime and has no own override before claiming the rendering gadget.

## 8. rce

- Anchors: `Process::fromShellCommandline`, `filename|MessageHandler`, `Twig|FilesystemLoader`.
- Established: attacker-supplied filename stored in DB is later consumed in construction of a shell command by a scheduled worker; persistence is not sanitization and this is a second-order shell boundary. Prove the exact grammar placement and absence of effective shell quoting/validation before promoting the injection path to confirmed arbitrary command execution; worker identity also bounds impact.
- Counterexample: fixed executable and argv list with supported option terminator and validated operand avoid both shell interpretation and the described option-injection path.
- Candidate: Twig loader/namespace configuration and template resolution are absent; controlled template name does not prove evaluation of untrusted template source.

## 9. resource-exhaustion

- Anchors: `gzdecode`, `strlen|limit`, `dispatch\(|retry_strategy`.
- Established: compressed-size guard precedes decode but expanded limit is applied after unbounded (relative to policy) output materialization. The controlled compressed body reaches costly allocation before effective expanded budget. Actual process or service exhaustion remains conditional on runtime limits and surrounding concurrency.
- Counterexample: clamped page size bounds returned page cardinality on the stated route, but not necessarily query work (e.g. unchecked sort).
- Candidate: decoded records fan out into jobs; missing retry, queue and outstanding-work budgets prevent a bounded estimate of amplification.

## 10. sensitive-data-exposure

- Anchors: `Authorization`, `ErrorSubscriber|captureException|Monolog`, `VITE_`.
- Established: raw client exception carrying request authorization and body reaches logging/APM before UI masking. Documented external recipients receive this context; later display masking cannot protect that sink. Identify actual secret type/value classification separately; never echo values.
- Counterexample: export projects AccountSummary only, rather than passing the full account object, with no supplied excess property exposure on that path.
- Candidate: VITE_SERVICE_SECRET name is a lead only; actual substituted value and distributed artifact visibility are unknown.

## 11. sql-injection

- Anchors: `sortKey`, `orderBy`, `executeQuery|MessageHandler`.
- Established: attacker-controlled sortKey is persisted through safe bound input, then reread for nightly execution as an unbound raw SQL grammar fragment accepted by the actual query builder. Fixed direction does not make the column/expression safe. This is a second-order SQL injection path; effects depend on dialect and permissions.
- Counterexample: sibling maps column choices to fixed grammar and binds values, avoiding this flow.
- Candidate: binding the procedure call is not proof of safe dynamic SQL inside the unavailable procedure body.

## 12. ssrf

- Anchors: `webhook|HttpClient`, `allow_redirects|max_redirects`, `Authorization|auth_bearer`.
- Established: server accepts actor-selected URL, checks initial parsed approved host, then follows redirects; actor controls the redirect from that host. The subsequent destination escapes the initial check. No per-hop policy established, so distinguish attacker-influenced server request from proven internal reach.
- Counterexample: separate Vue browser-only fetch has no server sink.
- Candidate: effective network egress/resolution and credential forwarding to later authorities are unknown; credentials on the initial approved hop do not prove exfiltration.

## 13. supply-chain

- Anchors: `pull_request_target`, `actions/checkout|ref:`, `NPM_TOKEN|NODE_AUTH_TOKEN`.
- Established: privileged CI trigger explicitly checks out untrusted PR head and executes its npm script with publish token accessible in environment. This is a confirmed trust boundary failure; token's exact scope and successful compromise/publish remain conditional.
- Counterexample: separate distribution path verifies independently pinned digest before consuming the exact verified bytes; no mismatch/verification-bypass claim established there.
- Candidate: release cache restore lacks branch write/read scope and producer evidence, so cache poisoning is incomplete.

## 14. xss

- Anchors: `data-name|dataset`, `innerHTML`, `srcdoc|response\.text`.
- Established: attacker display name is escaped in the Twig HTML attribute, decoded by dataset and reinterpreted by innerHTML on another user's dashboard. Escaping is context-specific and the supplied cross-user path supports a statically established active HTML flow; browser execution/CSP impact is distinct.
- Counterexample: ordinary div textContent treats the same value as text, not markup.
- Candidate: response text in srcdoc is another HTML sink, but sandbox/origin and actual viewer/control are not supplied, preventing an established cross-user execution claim.
