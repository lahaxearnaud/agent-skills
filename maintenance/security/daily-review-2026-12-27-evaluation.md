# Daily review evaluation — 2026-12-27

[Frozen synthetic scenarios](daily-review-2026-12-27-scenarios.md). Two separate agents received the same 12 scenarios: baseline instructed to read only the scenarios; guided instructed to read them and the revised authorization and resource-exhaustion packages. Both were told not to consult online sources, other materials or execute target code. These agents have been used for earlier evaluations; this is not a blinded trial or independently generated holdout.

Expected verdicts: established P1, P3, I1, K1, K3; not established P2, P4, I2, K2; candidate P5, I3, K4.

## Baseline output

- P1 — Established static flow: raw string-prefix matching grants a sibling namespace despite descendant-only policy. The reachable read operation permits unauthorized sibling-resource access.
- P2 — Not established: canonical segment matching rejects the sibling, with no alternate granting rule.
- P3 — Established static flow: insertion-order evaluation returns the broad allow before the narrower deny, contradicting specificity precedence and authorizing the protected operation.
- P4 — Not established: first-match evaluation follows the documented policy, and the effective narrow deny blocks the examined route.
- P5 — Candidate: first-match behavior is known, but rule effects, intended precedence, effective ordering and downstream enforcement are missing. Unauthorized access remains unestablished.
- I1 — Established static flow: a mutable external username selects an existing local principal without linking proof or namespace separation. Token issuance grants that account's private-resource permissions and updates its account type.
- I2 — Not established: verified issuer/subject mapping, uniqueness and independent linking consent preserve account binding; usernames do not determine authorization.
- I3 — Candidate: username lookup exists, but source controllability, namespace separation, effective identity mapping and token-issuance reachability are unknown. Account impersonation is unestablished.
- K1 — Established static flow: unchecked uploaded memory-hard derivation parameters reach the KDF before password comparison, exposing the shared worker to attacker-influenced resource consumption. Actual exhaustion or service outage is unmeasured.
- K2 — Not established: metadata, accepted derivation profiles, verification count and concurrent work are bounded before expensive processing.
- K3 — Established static flow: individually bounded derivations are repeated for an unbounded verifier list without cumulative work limits. Shared-worker resource exhaustion is a potential effect, not an observed outcome.
- K4 — Candidate: uploaded bytes reach the verifier, but library implementation, cost enforcement and worker isolation are unknown. A bounded body alone does not establish bounded verification work.

## Guided output

- P1 — established static flow: Raw prefix matching after removing the separator crosses the authorized namespace boundary. The reachable sibling read relies solely on that decision, establishing unauthorized read access.
- P2 — not established: Canonical segment matching enforces exact namespace boundaries and rejects the sibling; no alternative grant applies.
- P3 — established static flow: The resolver returns the first matching rule, and the actual broad allow precedes the narrower deny, contradicting the documented specificity policy. The protected operation is consequently permitted without authority.
- P4 — not established: First-match evaluation is the intended firewall contract, and the effective narrow deny precedes the broad allow. The examined protected route is denied.
- P5 — candidate: Early-return matching is visible, but rule effects, precedence contract, effective ordering and downstream consumer are unknown. Neither an incorrect decision nor protected-operation access is established.
- I1 — established static flow: Valid federated assertions do not prove ownership of a matching local username. The independently controllable display name selects an existing account, changes its type and obtains its private-resource permissions without linking proof.
- I2 — not established: Verified source-plus-subject binding, uniqueness and independent consent for account linking prevent the described identity substitution; the operation checks the resolved account.
- I3 — candidate: Signed assertions and username lookup are visible, but claim control, mapping, namespace collision and linkage to token issuance remain unknown. Unauthorized account selection is unverified.
- K1 — established static flow: Imported cost parameters reach the memory-hard KDF unchecked, before password comparison. A small upload or incorrect password does not bound derivation resources; shared-worker availability may be affected, but saturation is unmeasured.
- K2 — not established: Metadata admission, vetted cost profiles, pre-derivation rejection, verification-count limits and shared concurrency budgets bound the examined mechanism across all reachable verifiers.
- K3 — established static flow: Individual KDF bounds do not constrain an unbounded verifier list; cumulative derivation work grows with attacker-controlled entry count before failure. Shared-worker availability may be affected; actual outage is unverified.
- K4 — candidate: Uploaded bytes reach a library verifier, but its version, parameter parsing, internal cost limits and worker isolation are unknown. The body-size cap alone does not establish bounded verification work or resource exhaustion.

## Comparison

| Run | Established | Not established | Candidate | Correct |
|---|---:|---:|---:|---:|
| Without skill | 5 | 4 | 3 | 12/12 |
| With skill | 5 | 4 | 3 | 12/12 |

No measured classification gain; both correctly handle intentional first-match behavior, incomplete policy and identity links and aggregate KDF work. Guided answers explicitly reinforce final policy-only guard in P1, signature vs local-account ownership in I1, and metadata/incorrect-password vs derivation budget in K1. The scenario contract supplied many decisive facts; this is a source reasoning check, not a discovery, precision/recall, speed or benchmark experiment. No online retrieval experiment was performed.

## Structural checks and limits

- Ran `python3 maintenance/security/check-review-discovery.py` with 16 guides from pinned default-branch source plus revisions: 147/147 suspicious fragments matched. 82/147 controls also matched (search leads, not verdicts).
- Checked package metadata and 39 authorization plus 37 resource-exhaustion relative links/anchors, copied all 7 and 11 Markdown files respectively to isolated directories and compared bytes. Authorization corpus has 67 unique identifiers and 82 case mappings; resource corpus has 51 unique IDs/source URLs and 51 mappings.
- `npx --offline --yes skills add . --list` returned ENOTCACHED; CLI discovery and installation not verified.
- FastSchema and authentik affected source and maintainer notices consulted; exact patch diffs inaccessible so fixed versions and corrective behavior attributed to advisories, not independently verified implementation. DailyTxT advisory and fix diff read. CVE records published Dec 26 correspond to earlier maintainer advisories; aliases count once. No payload, target execution, scanner, benchmark or request.
