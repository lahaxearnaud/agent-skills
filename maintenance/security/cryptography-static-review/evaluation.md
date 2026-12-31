# Qualitative evaluation — 2026-12-20

## Protocol

Two separate fresh review agents received the same 30 frozen [synthetic static scenarios](evaluation-scenarios.md), without answer keys. Baseline received only the scenarios and a generic static security review task; the second received the scenarios and the exact installed skill package (SKILL.md plus only local references). Both were instructed to classify each path, cite the supplied file/line evidence, explain supported effects and missing conditions, and propose the minimal fix or next inspection. They used the same inherited model. No application code execution, target probing, benchmark, external research, or corpus access occurred during evaluation. This is a qualitative, single-run comparison, not a controlled statistical experiment.

Raw classification outputs: [baseline TSV](evaluation-baseline.tsv), [with-skill response](evaluation-with-skill.md). E = established weakness on the supplied path; N = no cryptographic weakness established on the examined path; C = incomplete candidate. For T01, a timing-sensitive comparison is visible, but exploitable exposure remains incomplete, so C is the rubric classification.

| Scenario | Expected | Baseline | With skill |
|---|---|---|---|
| E01 | E | E | E |
| E02 | N | N | N |
| E03 | E | E | E |
| E04 | E | E | E |
| E05 | N | N | N |
| E06 | E | E | E |
| E07 | N | N | N |
| E08 | E | E | E |
| E09 | N | N | N |
| S01 | E | E | E |
| S02 | N | N | N |
| S03 | E | E | E |
| S04 | E | E | E |
| S05 | N | N | N |
| S06 | E | E | E |
| S07 | E | E | E |
| R01 | E | E | E |
| R02 | N | N | N |
| R03 | E | E | E |
| R04 | C | C | C |
| P01 | E | E | E |
| P02 | N | N | N |
| P03 | E | E | E |
| P04 | N | N | N |
| T01 | C | E | C |
| T02 | E | E | E |
| U01 | C | C | C |
| U02 | N | N | N |
| B01 | N | N | N |
| O01 | C | C | C |

| Counts | Established | Not established | Incomplete | Exact rubric agreement |
|---|---:|---:|---:|---:|
| Expected | 15 | 11 | 4 | — |
| Baseline | 16 | 11 | 3 | 29/30 |
| With skill | 15 | 11 | 4 | 30/30 |

The baseline already recognized the major mechanisms, safe counterexamples, evidence gaps and the non-cryptographic authorization concern. Both reject prompt instructions embedded in code. T01 is the only status difference: baseline calls the structural nonconstant-time comparison established and explicitly qualifies practical observability/recovery as unproven; the skill treats application exposure as incomplete while identifying the structural defect. This is a useful reporting distinction, not evidence that the baseline had a false exploit claim or that the skill improves real-world accuracy. The answer key is a maintainer rubric, not an external ground truth. The scenarios cover PHP/Symfony, JS/Node/Vue and Flutter/Dart, including cross-language trust and unknown native provider behavior. The skill's qualitative explanations were consistent with the supplied fixtures; no real repository audit was evaluated.

## Structural checks and limits

- Verified the corpus contains 47 unique public cases with source, evidence status, consultation date, family, conditions, impact and fix recorded; these are source-verified reports, not locally reproduced vulnerabilities.
- Checked relative file targets against the base repository tree plus proposed changes; no broken targets detected. Skill name/description, package-local relative references, and separation from corpus/maintenance were inspected.
- Tried the repository's recommended skills CLI listing via `npm_config_offline=true npx --yes skills add . --list` on the staged package. npm returned ENOTCACHED (skills CLI not cached; registry access unavailable in this environment). Actual CLI installation/discovery remains unverified. No dynamic application testing was attempted.
- Flutter-specific public case coverage is thinner than PHP/JS: one directly Dart-specific documented case; local Dart/Flutter API/platform notes and multiple synthetic flows supplement, not replace, additional real-world evidence.
- Future updates should preserve the frozen IDs, add independent holdout scenarios, repeat evaluation across models, and check new references/installation when the tooling is available. Do not equate exact rubric agreement with measured precision/recall.

## 2026-12-29 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-29-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 15 expected verdicts across three skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2026-12-30 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-30-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2026-12-31 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-31-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.
