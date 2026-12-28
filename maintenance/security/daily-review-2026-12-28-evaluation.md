# Daily static review evaluation — 2026-12-28

## Scope and method

[Scenarios frozen before editing](daily-review-2026-12-28-scenarios.md): 12 synthetic cases, four for each mechanism. Two separate agent contexts in this session were tasked with the same scenario text: baseline without skills and guided with only the staged copies of the three installable skill packages and their references. Both were instructed not to consult corpus, expected verdicts, previous reviews or other agent outputs. No application, dependency, payload, prototype mutation, process execution or network request was performed. These are reused agent contexts assigned fresh evaluations, not a blinded external benchmark; exact model/version metadata was not exposed. The prompts stipulate many critical source facts. The comparison evaluates the returned distinctions, not discovery in a real codebase, statistical precision or recall.

## Expected and observed classifications

E = established, I = incomplete, N = not established for path/consumer. For P, first column is the known primitive/integrity path and second the effect on the specified consumer. P2 retains the explicitly stipulated earlier shared prototype mutation even when its effect is blocked. In P4 the gadget is known but the end-to-end chain is incomplete.

| Case | Expected | Baseline | Guided |
|---|---|---|---|
| P1 | E/E | E/E | E/E |
| P2 | E/N | N/N | E/N |
| P3 | E/E | E/E | E/E |
| P4 | I/I | I/I | I/I |
| R1 | E | E | E |
| R2 | N | N | N |
| R3 | N | N | N |
| R4 | I | I | I |
| A1 | E | E | E |
| A2 | N | N | N |
| A3 | E | E | E |
| A4 | I | I | I |

Both match all 12 effect/path verdicts. The baseline's P2 answer recognizes the earlier mutation in its explanation but labels integrity not established, contrary to the skill's separate primitive axis; guided explicitly retains the established primitive. Exact combined expected labels: baseline 11/12, guided 12/12. This is a distinction in a small stipulated synthetic case, not evidence of general detection improvement. Neither answer claims unobserved execution or extrapolates unspecified privileges. Outputs below are retained verbatim.

## Baseline

P1 — Integrity: established; effect: established. Proven same-realm prototype mutation suppresses insertion of the trusted restriction through inherited membership. The final reader honors false and returns a protected readable file. Require own properties and enforce the restriction at the reader.
P2 — Integrity: not established; effect: not established. The trusted own restriction remains true and is checked at the only reachable reader despite the established mutation. Preserve final enforcement.
P3 — Integrity: established; effect: established. Proven same-realm mutation causes forced-field copying to overwrite an own true restriction, while defaults skip restoration. The reader delivers protected file bytes. Require own-property reads and preserve trusted restrictive settings.
P4 — Integrity: incomplete; effect: incomplete. The consumer gadget is established, but no controllable prototype writer, realm, lifetime or required property value is demonstrated. Confirm these prerequisites and eliminate inherited option handling.
R1 — Established. Caller-controlled URL options select the process-backed strategy and executable, and a reachable send invokes it under service identity. Shell execution is unnecessary; further command capabilities are unspecified. Restrict strategy and executable selection to trusted configuration.
R2 — Not established. Validated typed SMTP fields cannot select a process-backed strategy; trusted code fixes the process-free transport. Maintain the allowlist and fixed strategy.
R3 — Not established. Execution-capable functionality exists, but configuration and process parameters are deployment-owned with no demonstrated caller influence. Preserve that trust boundary.
R4 — Incomplete. Untrusted connection data reaches the wrapper, but library semantics, strategy selection and send reachability are unknown. Inspect effective implementation and strictly allowlist options.
A1 — Established. Authorization covers the nominal identifier, whereas final URI resolution invokes a different protected operation using a credential permitted to access it. The unauthorized delegated operation is established; its specific consequences are unspecified. Validate and encode segments, then bind authorization to the final operation.
A2 — Not established. Exact canonical resource authorization, segment validation, fixed method/base and preserved routing bind the delegated request to its authorized resource. Retain those controls.
A3 — Established. Segment encoding leaves standalone dot segments meaningful to the effective client's normalization; the final protected resource differs from the authorized one and the service credential permits access. Reject dot segments and authorize the final canonical resource.
A4 — Incomplete. Caller-controlled URI data reaches a privileged client, but final normalization, router resolution and credential authority are unknown. Trace the final request and verify its authorization scope.

## Guided

P1 — Integrity: established shared prototype mutation and inherited-membership interference. Effect: established unauthorized protected-file disclosure; inherited false suppresses installation of the trusted restriction, and the reader delivers the file. Control: initialize trusted restrictions explicitly and enforce them at the reader.
P2 — Integrity: established earlier shared prototype mutation. Effect: not established for this consumer; the final reader checks the trusted own true restriction, which cannot be overridden through the shown path. Control: retain own-property policy enforcement.
P3 — Integrity: established shared prototype mutation and inherited-value materialization into an own property. Effect: established protected-file disclosure; the forced-field loop overwrites the trusted restriction and the defaults loop cannot restore it. Control: accept only validated own options and preserve trusted restriction precedence.
P4 — Integrity: incomplete end-to-end chain; the unsafe consumer gadget is established, but the writer, controllable value, realm and lifetime are unknown. Effect: incomplete protected-file disclosure. Control: enforce own-property restriction resolution and investigate separate mutation origins.
R1 — Established remote executable-selection flow: caller-controlled URL options select the process-backed strategy and executable, and a reachable send invokes it under service identity. Shell-disabled execution does not prevent executable selection; broader privileges and executable capabilities remain unknown. Control: fix strategy and executable in trusted code.
R2 — Not established: validated typed connection fields reach a fixed process-free SMTP strategy without arbitrary option merging. Control: preserve the narrow configuration schema and trusted strategy selection.
R3 — Not established: the factory is execution-capable, but its configuration is exclusively deployment-controlled, with no demonstrated remote influence. Control: maintain configuration trust boundaries.
R4 — Incomplete: a request-controlled connection string reaches a wrapper, but effective version, permitted options, process-strategy selection and send trigger remain unknown. Control: inspect those links and restrict accepted connection fields.
A1 — Established delegated-authorization bypass: the unencoded caller identifier resolves to a different protected sibling operation that the service credential authorizes but the caller cannot access. Control: validate and encode segments, then enforce authorization for the actual resolved resource and action.
A2 — Not established: canonical-resource authorization, semantic segment validation, dot-segment rejection, fixed method/base and verified routing preserve the authorized target. Control: maintain this end-to-end resource binding.
A3 — Established delegated-authorization bypass: `rawurlencode` preserves standalone dot segments, which the effective client normalizes into a different protected resource accessible under the service credential. Control: reject standalone dot segments before URI construction and authorize the effective target.
A4 — Incomplete: caller-controlled decoded data reaches privileged URI construction, but client normalization, remote routing and credential permissions are unknown. Unauthorized downstream activity remains unverified. Control: inspect those contracts and enforce canonical resource/action binding.

## Checks and limitations

- Repository discovery smoke test on staged copies of all 16 review guides: 150/150 suspicious fragments matched; 85/150 controlled fragments also matched (expected leads, not findings). Three additional commands compile and find their synthetic candidates. No claim of absence of false negatives in real applications.
- Copied each of the three staged skill packages into separate temporary directories: 12, 12 and 7 Markdown files respectively, with correct name frontmatter; all 41, 48 and 42 local Markdown links and anchors resolved inside the isolated copy. No external runtime-corpus dependency introduced.
- Validated corpus JSON/JSONL counts and unique IDs (57 PP cases including seven gadgets, 68 authorization source records; 12 command/process cases within 57 RCE cases), with corresponding source notes and mappings.
- Attempted `npm_config_offline=true npx --yes skills add . --list`: npm ENOTCACHED (CLI not in cache); actual CLI installation/discovery not verified. No package download attempted.
- Four primary maintainer notices consulted (three Nodemailer, one KnpLabs); CVE record for KnpLabs and Nodemailer release note consulted. No patch behavior executed; KnpLabs's linked diff could not be independently retrieved. The first two Nodemailer records represent related consumers, not independent pollution writers.
