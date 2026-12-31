# Daily static review evaluation — 2026-12-31

## Scope and evidence

The [nine frozen excerpts](daily-review-2026-12-31-scenarios.md) cover three mechanisms, supported by four recent public reports. Needle CVE-2026-162148 and Mojo::UserAgent CVE-2026-160289 illustrate distinct code paths sharing TLS-policy mutation across requests. CPython CVE-2026-159501 concerns plaintext buffer provenance during TLS upgrade. Pangolin CVE-2026-162461 concerns numeric path-driven dense array reconstruction before validation. Maintainer / security-group descriptions and linked fix diffs were consulted Dec 31; version details are historical, especially CPython older release branch availability. No live request, signature or workload used. Two existing source-only skills were extended; no packaging layout or scope change.

Compared default branch `a8a82bcec34825e201b903c5baa17c9ec1a7fb68` and open PRs (none at initial inspection). Existing cryptography methods address exact authenticated representations, verification conditions and key scope; they lacked specific reused TLS-state and upgrade-buffer recipes. Existing resource methods include sparse spreadsheet range iteration and declared allocation; the new JavaScript/TypeScript case adds a pre-schema dense-padding builder and targeted search rather than a second general resource skill. Other recent cases with already-covered mechanisms were not added. No claim that these are independent root causes.

## Scenario protocol

Frozen before writing the new guidance. Baseline received only the nine excerpts and generic static review request; guided received the same excerpts and the two staged skill packages with local references. Two separate agent contexts reused from previous evaluations, not fresh or blinded independent samples. Both instructed not to consult network, corpus, other answers or prior evaluation; no network lookup was requested or reported for the exercise, but network isolation was not technically enforced. No optional-online-source evaluation or execution of reviewed code. Labels concern only the specified path. Positive cases include material evidence; incomplete cases deliberately omit key facts.

| Case | Expected | Baseline | Guided |
| --- | --- | --- | --- |
| A1 | established | established | established |
| A2 | not established | not established | not established |
| A3 | candidate | candidate | candidate |
| B1 | established | established | established |
| B2 | not established | not established | not established |
| B3 | candidate | candidate | candidate |
| C1 | established | established | established |
| C2 | not established | not established | not established |
| C3 | candidate | candidate | candidate |

**9/9 exact rubric agreement for both agents.** Guided answer additionally mentions session-cache segregation in A1, no TLS primitive break in B1, and the sparse-storage counterexample in C3. Baseline already identified the key flaws, counterexamples and missing information, including transition races in B1 and cumulative work in C1. No measured classification improvement or general precision/recall claim. No independent holdout or application-level test.

### Baseline response

```text
A1	established	Diagnostic call mutates reusable agent verification policy; subsequent account request inherits disabled peer verification, violating authenticated TLS and potentially exposing account data to an on-path party. Actual interception is not established.	Isolate diagnostic transport and enforce certificate and hostname verification on every account connection.
A2	not established	Separate agents, independent caches and mandatory certificate/hostname checks prevent diagnostic settings from weakening the account transport.	Retain policy isolation and fail-closed account verification.
A3	candidate	Explicit per-request options are visible, but effective option precedence, agent reuse and connection policy are unknown; account authentication bypass is unestablished.	Inspect the exact client implementation and effective connection verification settings.
B1	established	Unread plaintext bytes survive the authenticated TLS transition and reach a consumer that trusts them as authenticated records; the handshake does not authenticate those retained bytes.	Reject pending plaintext and guard the transition against concurrent unauthenticated input.
B2	not established	Pending plaintext and transition-time plaintext are rejected; only verified TLS-stream records reach the authenticated consumer, and failure closes the connection.	Preserve strict upgrade-boundary validation.
B3	candidate	The upgrade precedes authenticated record consumption, but implementation, buffering and independent message validation are unknown; acceptance of unauthenticated bytes is unestablished.	Inspect transport replacement, read-ahead buffers and consumer validation.
C1	established	Caller-controlled numeric indices trigger synchronous dense padding before validation; encoded body and field-count caps do not bound expansion work or allocation. Shared-loop resource exhaustion is possible but unmeasured.	Validate numeric indices and enforce aggregate allocation/work budgets before and during reconstruction.
C2	not established	Checked index and depth limits plus an aggregate budget constrain every materialization operation before and during padding.	Retain pre-expansion validation and terminating budget enforcement.
C3	candidate	Reconstruction occurs before blueprint validation, but numeric grammar, representation and effective materialization caps are unavailable; excessive expansion is unestablished.	Inspect the reconstruction helper and its pre-allocation index and cumulative work limits.
```

### Guided response

```text
A1	established	Diagnostic request disables verification on the shared agent; subsequent account request inherits that setting. Required peer authentication is lost, permitting conditional interception or modification by a hostile network peer; no actual disclosure observed.	Isolate diagnostic and account transports, preserve immutable trust settings and segregate connection/session caches.
A2	not established	Separate agents and caches preserve account-specific peer and hostname verification; certificate or hostname errors terminate the connection.	The demonstrated isolation and fail-closed account policy should be retained.
A3	candidate	Contrasting request-level flags do not establish the effective handshake policy; client version, option mutation, agent sharing and connection setup are missing.	Inspect effective TLS context construction, option precedence and connection reuse across requests.
B1	established	Unauthenticated bytes survive in the reader during TLS upgrade and reach a consumer that trusts them as authenticated records. The handshake authenticates the peer, not the retained plaintext; record authenticity is compromised without breaking TLS itself.	Reject unexpected pending plaintext and implement a transition guard covering concurrent arrivals and buffered-data provenance.
B2	not established	Pending plaintext is rejected, concurrent plaintext arrival is guarded, handshake failure terminates the connection, and subsequent records originate exclusively from verified TLS data.	Preserve boundary checks and fail-closed upgrade behavior.
B3	candidate	The upgrade call and trusted record consumption are visible, but implementation/version, buffer handling and independent message validation are unknown.	Inspect actual provider upgrade semantics, read-ahead buffers, transition races and consumer authentication.
C1	established	Attacker-controlled parsed indices drive synchronous dense array padding before blueprint validation; body size and field-count caps do not bound allocated slots or work. Shared event-loop blocking and heap pressure are supported risks, not measured saturation.	Validate numeric ranges before reconstruction and enforce cumulative allocation/work and nesting budgets.
C2	not established	Checked index and depth limits, aggregate budgets, pre-allocation validation and terminal rejection cover every entry and padding operation. The specified numeric amplification path is bounded.	Preserve those controls across reconstruction and subsequent consumers.
C3	candidate	Reconstruction precedes validation, but numeric grammar, materialization behavior and internal caps are unknown; a sparse mapping may not incur proportional allocation.	Inspect the helper's numeric conversion, storage strategy, padding/iteration behavior and effective pre-work and aggregate limits.
```

## Structural checks and limits

- `python3 maintenance/security/check-review-discovery.py` on all 16 review guides: 161/161 suspicious excerpts matched, 95/161 contrasts also matched as expected. All three new recipes matched suspicious excerpts; two also matched controls; matching is not a finding.
- Parsed both corpora as JSON; 52 unique crypto records and 52 index entries (22 signatures/authenticated context, 7 encryption, 8 entropy, 9 passwords, 6 side-channel records); 54 resource records and 54 index entries (14 expansion, 19 complexity, 8 query, 10 shared resource, 3 quota). Source classes verified against README/PROVENANCE counts.
- Both staged packages' frontmatter, relative file targets, anchors and self-contained reference links checked; added local links verified.
- `npm_config_offline=true npx --yes skills add . --list` failed with ENOTCACHED (CLI unavailable in local cache); actual CLI listing and installation not verified. No package download attempted. Static direct-package checks only.
- Public source notices and fix diffs inspected and paraphrased; no private data submitted, no requests sent to vulnerable systems, no TLS handshake, payload, stress test, benchmark or scanner execution. Published impact is attributed, not locally reproduced.
