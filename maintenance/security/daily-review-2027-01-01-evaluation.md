# Daily review evaluation — 2027-01-01

## Protocol

Frozen [nine synthetic scenarios](daily-review-2027-01-01-scenarios.md), before editing: A (shared integration callback authorization), B (persisted credential recipient binding), C (nested serialization and redaction). Each family includes an established, controlled and incomplete path. Expected verdicts A1–C3: E/N/I/E/N/I/E/N/I. Baseline agent was asked to read only the frozen scenarios; guided agent the same scenarios and staged updated authorization and sensitive-data-exposure skill packages. Each was instructed to avoid corpus, other responses, web and target execution; this was not an enforced network sandbox. These are reused agent contexts, not independently blinded fresh samples. No live credentials, requests or application runtime.

## Recorded baseline output

```text
A1 | E | Existing shared connector bypasses the initiator's administrator check; valid state and provider authentication permit an ordinary member to replace its account and credentials. Enforce administrator authorization for all shared reconnects and before mutation.
A2 | N | All shared create/reconnect initiators require administrator authority; scoped single-use state, current grant verification and atomic consumption protect the callback. Preserve these controls; a callback browser session is not necessary under the stated contract.
A3 | I | Signed state precedes connector mutation, but its issuer, authorization scope, connector ownership and effective middleware are unknown. Inspect initiation and callback authorization.
B1 | E | Changing destination without supplying a credential preserves the existing organization key, and the outbound client sends it to the newly selected, unauthorized origin. Clear or replace credentials on scope changes and enforce recipient binding before dispatch.
B2 | N | Canonical scope changes atomically clear old credentials, and the outbound client verifies the credential against the effective recipient. Preserve transactional updates and final recipient checks.
B3 | I | Destination edits and optional credential inputs exist, but persistence behavior, credential scope and outbound dispatch are unknown. Trace retained credentials through the final effective recipient.
C1 | E | Nested JSON serialization escapes the confidential representation, defeating both redaction matchers; the unchanged notification discloses the confidential data to an unauthorized external channel. Build an allowlisted notification DTO excluding secrets before serialization.
C2 | N | The notification DTO contains only validated identifiers and fixed status; confidential values and arbitrary serialized arguments never enter the examined payload. Preserve this minimal projection.
C3 | I | Formatting, masking and notification calls are visible, but their behavior, confidential input reachability and recipient authorization are unknown. Inspect the final serialized payload and recipient policy.
```

## Recorded guided output

```text
A1 | E | `routes.py:10–15` checks administrator authority only when the connector is absent; an ordinary member obtains valid state for an existing shared connector and `callback.py:20–25` replaces its account and credentials. Enforce administrator authorization for both creation and reconnection, including callback completion. Downstream disclosure is not established.
A2 | N | `routes.py:10–15` requires administrator authority for every shared-connector operation; `callback.py:20–25` verifies the current grant and connector-bound, single-use state before mutation. The absence of a browser session at callback does not defeat this independently authorized grant.
A3 | I | `callback.py:20–25` verifies state integrity but does not establish who may obtain state or whether the target connector requires administrator authority. Inspect issuer, middleware, ownership, action binding and current authorization before mutation.
B1 | E | `settings.go:10–15` retains the organization credential when an operator changes destination without supplying a replacement; `client.go:20–25` sends it to the unauthorized recipient. Atomically invalidate incompatible credentials and enforce recipient binding at dispatch.
B2 | N | `settings.go:10–15` atomically clears credentials on effective-scope changes, including proxy changes; `client.go:20–25` attaches only credentials matching the effective recipient. The original credential cannot accompany the unauthorized destination on this path.
B3 | I | The edit accepts destination changes and optional credentials, but save/merge semantics, intended credential scope and actual outbound recipient are unavailable. Inspect omission handling, profile activation and final request construction.
C1 | E | `approval.go:10–15` double-serializes confidential content into a representation missed by both redaction matchers, then sends it through `notify.go:20` unchanged to an explicitly unauthorized audience. Construct allowlisted summaries or redact structured content before final encoding.
C2 | N | `approval.go:10–15` builds an allowlisted DTO containing only validated identifiers and fixed status; confidential arguments, nested serialized data and original responses never reach the external recipient. Preserve this minimal projection.
C3 | I | Formatting, masking and notification calls exist, but confidential input, residual representation, masking effectiveness and recipient authorization are unknown. Trace the exact final delivered representation and configuration before concluding disclosure.
```

## Results and limitations

Baseline 9/9, guided 9/9; both distinguish all three positives, controls and incomplete paths. No categorical detection improvement measured. Guided reasoning explicitly identifies the callback action/target and current grant, separates downstream disclosure from configuration mutation, and supplies source line evidence. These are qualitative observations, not a scored rationale or precision/recall improvement. The deliberately simplified scenarios state important policy and reachability facts; they are not real-project detection benchmarks.

## Maintenance checks

- All 16 review discovery guides checked using repository `maintenance/security/check-review-discovery.py`: 164/164 synthetic suspicious snippets found; 97/164 controlled snippets also matched, expected discovery leads, not verdicts. Three added search recipes matched their suspicious fragments.
- Validated corpus JSON/JSONL counts and unique IDs (authorization 74; sensitive data exposure 57, 32 maintainer/25 reviewed; serialization 4, transport 17), and 101 package-relative Markdown reference links including anchors for both changed packages. Verified skill front matter and all references staged from the default branch plus proposed changes.
- Attempted offline `npx --yes skills add . --list`: npm ENOTCACHED (CLI unavailable); no CLI installation verification. Package-contained references checked without network.
- Maintainer sources and public CVE records consulted. Linked TimeTracker and ARTEX corrections inspected as source text; Stormkit linked correction not independently retrieved. No exploit, app or production test, no actual credentials or sensitive data collected.
