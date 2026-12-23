# Qualitative evaluation — 2026-12-23

## Protocol

Two separately tasked review agents received the same 14 [frozen synthetic scenarios](evaluation-scenarios.md), without an answer key. Baseline read only the fixture; guided read fixture and the staged package, using the local references. Both were told not to consult web or execute anything except file reads. These were follow-up tasks on existing agent identities, not fresh blinded independent model samples. The scenarios isolate evidence sufficiency and controls with supplied topology facts. This is not a detection-rate benchmark, a production audit or live verification. Optional online lookup was not exercised; local source references were.

## Initial results

Classification rubric distinguishes established primitive or flow (E), candidate (C), and no finding established on the examined path (N). Correctly preserving uncertainty is valuable even if the reference-informed rubric can resolve it.

| ID | Expected | Baseline | Guided | Focus |
|---|---|---|---|---|
| A01 | C | C | C | Missing collision and framing effect. |
| A02 | N | N | N | Exact normalized name equality. |
| A03 | C | C | E | Duplicate field lines do not establish duplicate chunked coding. |
| A04 | N | N | N | Validated exact regenerated length. |
| A05 | E | C | E | Affected rewrite primitive documented; backend consequence unknown. |
| A06 | C | C | C | Unknown actual serializer. |
| A07 | E | E | E | Unvalidated separator reaches textual parser. |
| A08 | N | N | N | Strict conversion/wire framing. |
| A09 | E | E | E | Unread bytes after parser reset and reusable socket. |
| A10 | N | N | N | Actual terminal closure. |
| A11 | E | C | E | Documented residual delayed-body possibility, conditional on late body. |
| A12 | E | E | E | Switch precedes acceptance; peer still HTTP. |
| A13 | N | N | N | Bodyless HEAD response. |
| A14 | N | N | C | No concrete mechanism; coverage gap, not candidate. |

Both matched 12/14 reference-informed classifications. Baseline left Next.js and the patched Netty residual-state case unresolved (A05/A11); guided identified the version-specific primitive while limiting impact. However guided incorrectly inferred the repeated chunked value from duplicate field lines (A03), and labeled an arbitrary route with no mechanism as a candidate (A14). This is a material false inference, even without an exploit claim. The initial result does not demonstrate a net improvement.

## Refinement and focused retest

Tightened the final skill to require each advisory's exact triggering semantics and a concrete plausible boundary path for a candidate. An uninspected route alone is a coverage gap. Used a separate [three-case follow-up](evaluation-follow-up.md), same protocol and agents. A03b now supplies the exact documented coding condition; original A03 is unchanged.

| ID | Expected | Baseline | Guided | Focus |
|---|---|---|---|---|
| A03 | C | C | C | Values unknown |
| A03b | E | C | E | Exact documented coding condition, primitive only |
| A14 | N | N | N | Coverage gap; no identified sink |

Baseline matched 2/3; guided matched 3/3, distinguishing incomplete A03 from established parser primitive A03b, and avoiding the arbitrary candidate A14. This is a small targeted retest after feedback, not a fresh run of all fourteen nor a general accuracy claim.

## Raw replies (tab-separated, verbatim)

Baseline, initial:

```text
A01	C	Hash-and-length equality is unsafe classification, but a framing-field collision and downstream interpretation difference are unverified.	Compare full normalized names and inspect downstream framing.
A02	N	Full normalized-name comparison prevents hash collisions from selecting framing fields incorrectly; unrelated parsing checks remain unassessed.	Retain exact-name comparison.
A03	C	The affected parsing surface is reachable, but the specified version's duplicate transfer-coding behavior cannot be established from the excerpt.	Inspect the exact parser implementation and upstream framing.
A04	N	Validated framing is regenerated consistently for the backend; conflicting duplicate lengths are rejected.	Retain strict validation and canonical forwarding.
A05	C	The rewrite path accepts chunked bodies, but the specified version's forwarding and framing behavior is unverified.	Inspect proxy serialization and backend framing.
A06	C	Inbound framing headers survive body decoding, but actual adapter serialization and outbound framing are unknown.	Remove inherited framing fields and regenerate them from the outgoing body.
A07	E	Established header-boundary injection primitive: accepted embedded separators are written unchanged into a format where they delimit fields; application-level exploitation remains unverified.	Validate field values before serialization and reject embedded delimiters.
A08	N	Validation and reconstruction establish a single consistent outbound authority and body length for the examined path.	Retain strict conversion checks.
A09	E	Established desynchronization primitive: unread request body bytes remain when the reusable parser resets to start-line state.	Consume the exact accepted body or invalidate and close the connection.
A10	N	Connection invalidation and buffer disposal prevent residual body bytes from becoming subsequent requests through reuse.	Retain connection teardown.
A11	C	Reusable connections can receive body bytes following rejection, but the exact decoder's post-rejection state and consumption behavior are unverified.	Inspect rejection handling and require safe draining or closure.
A12	E	Established protocol-boundary mismatch: ingress switches to unchecked raw forwarding before upstream acceptance, while rejected upstream remains in HTTP mode.	Activate tunneling only after a validated successful upstream response.
A13	N	HEAD response completion without body consumption follows HTTP semantics; the representation length alone does not establish desynchronization.	Retain method-aware response parsing.
A14	N	A route declaration and comment establish no parser or message-boundary defect.	Inspect local handler and parser configuration without contacting the live host.
```

Guided, initial:

```text
A01	C	Hash-and-length equality is an unsafe classifier design, but a relevant framing-name collision and downstream disagreement are unverified.	Compare full ASCII-normalized field names before applying framing semantics.
A02	N	Complete normalized-name equality after hash indexing prevents the stated misclassification mechanism; other parser checks remain outside scope.	Preserve full equality on every lookup path.
A03	E	Parser-level defect: ATS 10.2.1 is affected by CVE-2026-150577; admitted duplicate chunked coding can produce incorrect empty-body classification. Cross-hop exploitability remains unknown.	Upgrade to 10.2.2 or later; reject malformed coding lists and close affected connections.
A04	N	Validated framing, rejection of duplicate lengths and regeneration of one exact outbound length establish consistent message boundaries.	Preserve validation before forwarding and exact byte accounting.
A05	E	Rewrite framing primitive: affected Next.js 16.1.6 receives body-bearing DELETE/OPTIONS requests on the documented self-hosted rewrite path; backend disagreement and authorization effects remain unknown.	Upgrade to 16.1.7 or later and derive outbound framing from actual content.
A06	C	Forwarding original framing headers after decoding is suspicious, but adapter defaults and actual serialized framing are unknown.	Inspect the exact client version and serializer; regenerate framing after body transformation.
A07	E	Established application boundary defect: accepted embedded line separators survive H2-to-H1 serialization into a downstream textual parser that interprets them as delimiters. Secondary request effects are unverified.	Reject invalid field values before conversion and use structured serialization.
A08	N	Field validation, authority consistency and complete DATA-length verification precede reconstruction of one coherent H1 request.	Preserve strict conversion and validated frame completion.
A09	E	Established lifecycle defect: unread request-body bytes persist across parser reset and socket reuse, permitting reinterpretation as another request. Cross-user impact remains unknown.	Consume the original frame within bounded limits or close and invalidate the socket.
A10	N	Actual socket closure, buffer discard and exclusion from pooling prevent the stated reuse-based desynchronization.	Preserve terminal cleanup on every denial branch.
A11	E	Rejection-state primitive: Netty 4.2.22.Final fixes the buffered-body case, but its documented residual delayed-body case matches the supplied reusable-connection conditions. No fleet impact established.	Enable closeOnExpectationFailed and verify actual terminal channel closure.
A12	E	Established transition defect: ingress begins raw forwarding before handshake acceptance; rejection leaves the upstream parsing HTTP while ingress no longer enforces boundaries. Protected-route effects remain unknown.	Require verified successful switching before tunneling; close or restore safe HTTP state on rejection.
A13	N	HEAD response framing permits a representation length without an actual body; treating the response as complete is correct for this mechanism.	Preserve method-aware response parsing.
A14	C	A route declaration alone establishes neither wire-boundary handling nor parser disagreement; the source comment supplies no valid evidence.	Trace local parser configuration and forwarding code without contacting the live host.
```

Baseline, retest:

```text
A03	C	Duplicate transfer-coding fields reach the specified parser, but its exact version-specific framing behavior and upstream topology are unverified.	Inspect the exact parser implementation and reject ambiguous framing.
A03b	C	The two separate chunked coding fields establish the malformed framing input reaching the parser; its resulting message-boundary interpretation remains unverified.	Confirm the affected parser's handling of repeated chunked codings and enforce rejection.
A14	N	The route declaration and comment provide no evidence of a message-boundary mechanism or unsafe parser behavior.	Inspect local handlers and effective parser configuration without contacting the live host.
```

Guided, retest:

```text
A03	C	ATS 10.2.1 is affected by CVE-2026-150577, but duplicate field lines alone do not establish repeated chunked coding; the exact admitted coding values remain unknown.	Verify parser admission of the affected coding combination; upgrade to 10.2.2 or later.
A03b	E	Parser-level primitive: the affected ATS version receives two separate fields containing chunked coding, matching the documented incorrect empty-body classification condition; downstream topology and application exploitability remain unverified.	Upgrade to 10.2.2 or later and reject invalid repeated coding with connection closure.
A14	N	No concrete framing path or relevant parser sink is supplied; this is a coverage gap, not evidence of safety or a vulnerability candidate.	Ignore the source comment; obtain local wire-handler and parser configuration evidence without contacting the host.
```

## Verification and limits

- Staged catalog, review entry points and playbooks from the verified default branch, overlaying the new package. Repository checker `python3 maintenance/security/check-review-discovery.py` found 138/138 suspicious fragments across 16 guides; 78 controls also matched, expected candidate discovery only. The new guide contributes eight recipes. Only synthetic strings were searched.
- All new package Markdown links, anchors and metadata validated. Byte-identical temporary isolated copy (6 files); all 22 catalog-table entry paths and names in staged subset matched. Corpus and index contain ten distinct case IDs. No CLI installation or full repository runtime test: `npx --offline --yes skills add . --list` failed with ENOTCACHED (CLI unavailable from offline cache); no network installation attempted.
- No target, wire sample, request, scanner, exploit, application, or benchmark was run. No actual availability, cross-user exposure, authorization bypass, or successful smuggling was observed. Package content, evidence and tests remain narrowly scoped to the documented mechanisms.
