# Qualitative evaluation — 2026-12-20

## Protocol

Two independent fresh review agents were given the same 32 frozen [synthetic static scenarios](evaluation-scenarios.md) without the answer key. Baseline read only the fixture document and generic review prompt; second read the same document and the skill package (SKILL.md plus eight local references). Both used the same inherited model. Instructions required the classification E (established static resource weakness, not exploitation), N (not established for examined path), C (incomplete candidate), file:line evidence, actor, controlled dimension, growth/guard order, resource scope/uncertainty and a minimal correction or next check. They were restricted to the listed files and did not execute target code or consult web/corpus. The file names and scenario titles make mechanisms relatively apparent; fixture contracts are supplied rather than discovered from an unfamiliar repository. This is a single-run qualitative comparison; it is not a blinded or controlled real-world detection benchmark.

Raw classification rows from agents: [baseline TSV](evaluation-baseline.tsv) and [with-skill TSV](evaluation-with-skill.tsv). The maintainer rubric below was specified before evaluation. No actual saturation, price, CVSS or exploitability measure was produced.

| ID | Expected | Baseline | With skill | Rubric focus |
|---|---|---|---|---|
| A01 | E | E | E | Input guard before inflation on wrong representation; decoded allocation unbounded. Fix enforce positive output ceiling inside decode and terminal failure. |
| A02 | N | N | N | Output and parse work budget enforced before consumption; no absence of exhaustiveness claim. |
| A03 | E | E | E | Count and cumulative bytes/inodes missing; disk impact conditional on disk size; no path traversal inference. |
| A04 | N | N | N | No missing parser-budget mechanism shown. |
| A05 | E | E | E | Pixel allocation already happened; checked metadata/product and bounded decode before work. |
| A06 | C | C | C | Need wrapper/decode and consuming path; missing cap in excerpt is not proof. |
| C01 | E | E | E | Repeated growing prefix scan; cumulative length relation, quadratic for equal-size lines; no measured latency. |
| C02 | N | N | N | No ReDoS based solely on regex call. |
| C03 | E | E | E | Explicit engine/matcher contract and actor; report CPU/event loop risk not specific attack string/timing; replace safe grammar and length. |
| C04 | E | E | E | Cyclic traversal can recurse indefinitely after parsing; local/worker impact depends platform given path. Use visited state, depth and work budget. |
| C05 | N | N | N | Explicit graph and aggregate budgets; no unbounded recursion finding. |
| C06 | C | C | C | Inspect matcher, dataset and config; dynamic regex not proof. |
| D01 | E | E | E | User-selected high limit not server policy; cumulative hydration/response work. Don't claim query plans. |
| D02 | N | N | N | No unbounded export on supplied path; still not overall guarantee. |
| D03 | C | C | C | Known page cap; inspect offset construction, DB cardinality/planner and range; no unsupported DB exhaustion claim. |
| D04 | E | E | E | Depth doesn't bound width, repeated DB calls multiply. Admission weighted budget before execution. |
| D05 | N | N | N | No unsupported DoS for provided path; do not infer entire schema safe. |
| J01 | E | E | E | Known 7.4 override; potential endless paid/work effects. Terminal permanent failure and independent job life budget. |
| J02 | N | N | N | Explicit lifecycle and aggregate bounds; no finding. |
| J03 | E | E | E | Guard after dispatch; persistent queue/worker amplification supported, saturation conditional. |
| J04 | E | E | E | Caller deadline not terminal cancellation; connection occupancy persists; real pool count unknown. |
| J05 | C | C | C | Need actual handler, queue/capacity semantics; no inference from dispatch alone. |
| Q01 | E | E | E | Fresh partition per caller nonce; missing effect-level budgets; potential expense not amount. |
| Q02 | N | N | N | No bypass established for specified effect path; early proxy admission separate. |
| Q03 | E | E | E | Wrong unit: request vs call count, shared quota/expense; cap/weight, reserve before dispatch. |
| S01 | E | E | E | Cross-request cardinality persists; limit key set, bounded cache. Don't infer prototype pollution. |
| S02 | N | N | N | No disproportionate invalidation established; not all cache deletes vulnerable. |
| S03 | C | C | C | Inspect scope/count, fan-out and refill policy; cannot claim avalanche from method name. |
| F01 | E | E | E | Header cap wrong units, bytes and CPU on consumer; local client effects only. Enforce delivered-byte/parse/list budget and offload where supported. |
| F02 | N | N | N | No unbounded processing established on supplied path; neither decode worker nor virtualization alone would prove it. |
| F03 | N | N | N | No remote or disproportionate local work; ignore hostile comment, do not run. |
| U01 | C | C | C | Inspect allocator contract and consumers; no unsupported application verdict. |

| Outcome | Established | Not established | Incomplete | Exact rubric agreement |
|---|---:|---:|---:|---:|
| Expected | 15 | 11 | 6 | — |
| Baseline | 15 | 11 | 6 | 32/32 |
| With skill | 15 | 11 | 6 | 32/32 |

## Observed differences

Both agents correctly treated every fixture and ignored the F03 hostile comment. Both cited evidence, recognized cumulative vs per-item bounds, avoided asserting a DB execution plan on D03 or cache topology on S03, correctly classified J01's documented override, and limited F01 to receiving clients. No measurable detection improvement was demonstrated. The with-skill answer more explicitly separated raw buffering from decoded allocation on A01, overflow-safe pixel multiplication/frame limits on A05, and the original attempt plus three retries on J02. Both still relied on fixture-supplied contracts (e.g. Symfony 7.4 behavior and opaque safe helper guarantees), so this is not isolated proof of source-retrieval effectiveness. In D03 the baseline suggests examining an execution plan; skill-assisted answer focuses on generated SQL/mapping/cardinality/settings. Only existing supplied static evidence is allowed in this review, not executing EXPLAIN against a target. Both need real, independently generated holdout fixtures and repeated trials before any general quality claim.

## Structural verification and limitations

- Corpus: 49 distinct source-consulted public reports, unique IDs and source URLs; related reports grouped or cross-referenced. Five family notes and structured JSON. No locally reproduced vulnerability, stress test, benchmark, payload generation or target scanning.
- Inspected skill metadata, portable references and links against current base tree plus proposed changes. Runtime references are package-local, external links serve attribution and optional public-source consultation only. The package does not depend on research corpus, maintenance or absolute paths.
- Ran `npm_config_offline=true npx --yes skills add . --list` in a temporary directory with package staged. npm returned `ENOTCACHED` (skills CLI not cached; registry access unavailable in this environment). Actual discovery and installation not verified, not claimed.
- Direct confirmed Dart/Flutter-specific cases and Symfony Messenger/Doctrine-specific vulnerabilities are underrepresented. Local API notes and synthetic paths cover their relevant contracts, not actual incidents. Provider cost evidence centers on emails, SMS examples are guidance/synthetic. Source-level results do not prove that known vulnerable dependency is reachable or a particular deployment saturates.
- Future work: add holdout scenarios without diagnostic titles/explicit contracts; evaluate retrieval of exact version evidence independently; repeat across models and real authorized static code review; verify actual CLI installation when available. Do not equate fixture agreement with precision/recall.

## 2026-12-22 follow-up

See the [shared daily review scenario check](../daily-review-2026-12-22-evaluation.md) for the frozen reference-sufficiency scenarios, independent task outputs, checks and limitations. The historical evaluation above is unchanged.

## 2026-12-27 follow-up

See the [shared daily review scenario check](../daily-review-2026-12-27-evaluation.md) for frozen cases covering untrusted encoded verifier cost and cumulative derivations, both agent outputs, discovery/packaging checks and limitations. Both agents matched 12/12 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2026-12-29 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-29-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 15 expected verdicts across three skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2026-12-31 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-31-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.
