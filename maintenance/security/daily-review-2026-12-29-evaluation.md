# Daily static review evaluation — 2026-12-29

## Method and expected decisions

[Frozen synthetic scenarios](daily-review-2026-12-29-scenarios.md) were written before changing the skill packages. Five mechanisms, three cases each (positive, negative, incomplete). Separate agent contexts were instructed to review the same text without skills (baseline), and with only the staged copies of the three relevant skill packages (guided). They were instructed not to consult corpus, expected decisions, previous reviews, other answers or network. No audited code, cryptographic probes, payloads, network requests or workload execution. These are reused agent contexts assigned separate evaluations, not a blinded external benchmark; exact model/version metadata was not exposed. The cases stipulate key facts; this is qualitative assessment of reasoning, not a real repository discovery or precision/recall experiment.

| Scenario | Expected | Baseline | Guided |
|---|---|---|---|
| A1 | E | E | E |
| A2 | N | N | N |
| A3 | I | I | I |
| A4 | E | E | E |
| A5 | N | N | N |
| A6 | I | I | I |
| R1 | E | E | E |
| R2 | N | N | N |
| R3 | I | I | I |
| R4 | E | E | E |
| R5 | N | N | N |
| R6 | I | I | I |
| C1 | E / established effect | E / established effect | E / established effect |
| C2 | N / not established effect | N / not established effect | N / not established effect |
| C3 | I / incomplete effect | I / incomplete effect | I / incomplete effect |

E = established from supplied source facts, N = not established for the examined path, I = incomplete. Both agents matched all 15 expected verdicts, including separate cryptographic binding and downstream effect. Guided explicitly limits the Avatica-like scenario to demonstrated fetch and distinguishes trusted local cancellation, but baseline also reasons correctly about the missing links. No measured improvement in classification; neither claims observed saturation/execution or cryptanalytic break. Expected labels are deliberately not included in the evaluator prompt. Retained exact answers below.

## Baseline

A1 — Established. The connection ownership check does not bind the separately resolved statement to that connection; another user's live statement returns its rows to the caller. Verify the statement's immutable originating connection and its owner before every operation.

A2 — Not established. Fetch, execute and close all enforce ownership of the same statement's originating connection, with no supplied alternate path or reuse race. Preserve these checks.

A3 — Incomplete. A caller-selected cursor reaches a global registry, but allocation, provenance, ownership binding and backend scope are unknown. Inspect handle issuance and every consumer's ownership checks.

A4 — Established. Cloning removes the private-note relationship from otherwise unauthorized attachments, and destination authorization makes their bytes readable. Independently authorize copied children and preserve their restrictive visibility.

A5 — Not established. Unauthorized children are excluded, stricter visibility and ownership are remapped, and history/export do not expose filtered data. Preserve these controls across all copy paths.

A6 — Incomplete. The caller selects attachment copying, but child authorization, copy semantics and destination access rules are unavailable. Trace copied objects through destination permissions and retrieval.

R1 — Established. Repeatable peer-caused initialization and cancellation bypass the work budget; concurrent-stream limits constrain occupancy rather than cumulative churn. Charge all peer-caused work and enforce cumulative admission limits. Actual saturation remains unmeasured.

R2 — Not established. All peer-caused cancellations consume the shared work budget, exhaustion prevents further work, and creation rate and shared admission are bounded. Retain consistent accounting.

R3 — Incomplete. A concurrent-channel limit exists, but reset/error semantics, exposure and cumulative admission controls are unknown. Trace channel creation and termination through the provider and budget.

R4 — Established. Unbounded chain count and aggregate verification work reach a synchronous shared event loop before trust is established. Individual key limits do not bound total cost. Bound chain size, count, cumulative work and admission; actual service disruption remains unmeasured.

R5 — Not established. Input dimensions, cumulative verification/comparison work and worker admission are bounded before expensive processing. Preserve the documented work envelope.

R6 — Incomplete. Peer data reaches a validation wrapper, but internal limits, cost, isolation and reachability are unknown. Inspect the effective implementation and execution context.

C1 — Established semantic binding weakness: the reachable browser conversion truncates approved text into bytes interpreted as a different field value. Downstream impact: the protected consumer accepts the different value under the signature. This is not evidence of an Ed25519 primitive failure or key compromise. Display, sign and verify the same validated canonical bytes.

C2 — Not established. Approval, signing, verification and interpretation share the same canonical UTF-8 bytes; the problematic string conversion is unreachable. Downstream semantic substitution is not established. Preserve strict byte-oriented interfaces.

C3 — Incomplete. The string and UTF-8 label alone do not establish lossy conversion; effective runtime, conversion code, input control and consumer semantics are missing. Neither a cryptographic binding defect nor downstream impact is established. Inspect these contracts and use explicit canonical bytes.

## Guided

A1 — Established: Ownership of the caller-supplied connection is checked, but the independently resolved statement belongs to another user's connection; fetch returns foreign rows. Control: validate immutable statement-to-connection ownership against the authenticated actor before every operation. Impact is limited to the demonstrated cross-user fetch.

A2 — Not established: Every supported operation checks the resolved statement's originating connection and authenticated owner prior to using that exact object. Control: preserve this binding through reuse, replacement and cleanup.

A3 — Incomplete: A global cursor registry is visible, but allocation, ownership, connection binding and backend scope are unknown. Control: trace cursor provenance and enforce ownership at every lookup; unauthorized access remains unverified.

A4 — Established: Clone permission on the public parent does not authorize private children. Copying attachments without their restrictive relationship makes them downloadable under the destination's public policy. Control: independently authorize source children and preserve restrictive relationships.

A5 — Not established: The worker filters unauthorized children, remaps restrictive visibility, enforces destination permission, and excludes filtered rows from ancillary outputs. Control: retain these checks across all copy and export paths.

A6 — Incomplete: Attachment copying may cross a child-level permission boundary, but helper behavior, source authorization and destination visibility are missing. Control: inspect those three links; disclosure is unverified.

R1 — Established: Repeatable peer-caused error cancellations consume initialization work without charging the cancellation budget. Immediate release permits cumulative churn despite bounded occupancy. Control: charge equivalent peer-induced terminal events and enforce creation/work budgets. Actual saturation is unmeasured.

R2 — Not established: All peer-caused terminal cancellations count toward a shared budget; terminal connection closure, bounded creation rate and shared admission prevent the stated bypass. Trusted local cancellations need not be charged equivalently.

R3 — Incomplete: Concurrent-channel limits address occupancy, but peer-triggered reset semantics, exposure and cumulative admission are unknown. Control: inspect all terminal branches and their budget enforcement; exhaustion remains unverified.

R4 — Established: Remote certificate count and cumulative variable-cost verification are unbounded on a shared synchronous event loop, even though individual keys are bounded. Control: enforce aggregate verification cost, chain count and admission before expensive work. Event-loop availability risk is established structurally, not measured.

R5 — Not established: Chain bytes, count, key parameters, aggregate verification and structured comparison work are bounded before expensive operations, with shared admission. Control: preserve the documented cumulative envelope.

R6 — Incomplete: A wrapper receives peer certificates, but parser limits, verification cost, exposure and isolation remain unknown. Control: inspect actual provider contracts and aggregate budgets; no exhaustion outcome is established.

C1 — Established binding weakness: The browser's lossy code-unit conversion signs bytes differing from the approved semantics despite the UTF-8 option. Downstream impact: established acceptance of a different security-relevant field by the protected consumer. Control: canonicalize, faithfully encode and approve the exact signed bytes. No cryptanalytic break or key compromise is established.

C2 — Not established: Explicit UTF-8 byte arrays bind the approved semantics, signature and strictly interpreted consumer representation; no lossy fallback is reachable. Downstream mismatch is not established. Control: maintain identical encoding and parsing across supported runtimes.

C3 — Incomplete: A UTF-8 label does not prove faithful conversion, but runtime branch, implementation, input control and consumer semantics are unavailable. Binding weakness and downstream impact remain unverified. Control: inspect the effective bundle and require explicit canonical byte encoding.

## Checks and limitations

- Repository's `python3 maintenance/security/check-review-discovery.py` against staged copies of 16 review guides: 155/155 suspicious fragments found; 90/155 controlled fragments also matched (expected leads, not findings). Five new read-only recipes with counterexamples. Smoke test for search syntax/matches only.
- Copied three staged packages into isolated temporary directories: 7, 11, 11 Markdown files; correct name frontmatter; all 48, 45, 37 local links and anchors verified respectively. Corpus and maintenance files are not needed for installed operation.
- Validated corpus JSON/JSONL counts and unique IDs: 70 authorization source records, 53 resource records, 48 cryptography records; verified family and source-status counts for structured resource and crypto corpora. Existing structured records preserved.
- Attempted `npm_config_offline=true npx --yes skills add . --list`: npm ENOTCACHED because CLI not present in cache. No registry download attempted; actual CLI discovery/installation not verified.
- Five primary advisories and Apache HttpComponents fix diff consulted; Avatica release history confirmed affected action and fixed version but linked issue inaccessible; other fixed versions and effects attributed to source notices, not independently reproduced. New controls are reviewer inferences applied to analogous source paths. Real code recovery, live severity and broader incident effects remain unmeasured.
