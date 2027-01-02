# Qualitative evaluation — 2026-12-20

## Protocol

Two independent fresh review agents received the same 32 frozen [synthetic scenarios](evaluation-scenarios.md), without the expected rubric, using the same inherited model. Baseline read only the scenario document and generic review prompt; second used the skill and eight packaged references. Each was restricted to those files, no browsing, execution, secret validation, corpus consultation or communication with the other agent. Each returned one E (established statically), N (not established on supplied path), or I (incomplete candidate) verdict with file:line evidence, intended and actual reader/precondition, fix/next check. The rubric was specified before evaluation. The agents were instruction-restricted to offline use (not separately network-sandboxed); no web consultation was requested or reported. Each verdict concerns the supplied path, never a reproduced incident.

Raw outputs: [baseline TSV](evaluation-baseline.tsv) and [with-skill TSV](evaluation-with-skill.tsv). Scenario descriptions are synthetic file/line excerpt summaries and explicit contracts, not actual executable projects; they deliberately simplify finding the critical path. Titles identify domain but not expected verdict. No secrets or target execution involved.

| ID | Expected | Baseline | With skill | Rubric focus |
|---|---|---|---|---|
| 01 | E | E | E | Account.php:21 -> AccountController.php:11 -> authenticated browser outside server key boundary; explicit DTO. |
| 02 | N | N | N | Only approved DTO fields, no key flow. |
| 03 | E | E | E | Trace absence doesn't remove message; safe public error. |
| 04 | N | N | N | No sensitive output on supplied path. |
| 05 | E | E | E | Nested header remains before provider sink. |
| 06 | N | N | N | Allowlist removes sensitive copies. |
| 07 | E | E | E | Config copied to external event; redact before capture. |
| 08 | N | N | N | Allowlist before external SDK. |
| 09 | I | I | I | No actual event/recipient link, inspect init/capture. |
| 10 | E | E | E | Build graph distributes privileged key. |
| 11 | N | N | N | Public identifier, private key not bundled. |
| 12 | I | I | I | Data sensitivity unresolved; do not validate key. |
| 13 | E | E | E | Actual JS transmits full URL regardless of referrer policy. |
| 14 | N | N | N | No sensitive representation or transfer. |
| 15 | I | I | I | Potential secondary recipients unknown; don't assert exfil. |
| 16 | E | E | E | Cross-principal key; partition or no shared cache. |
| 17 | N | N | N | Key isolation; no cross-user reuse. |
| 18 | I | I | I | Missing header not evidence of shared recipient; inspect effective deployment. |
| 19 | N | N | N | Fake and not shipped. |
| 20 | I | I | I | Uncertain sensitivity; avoid external validation. |
| 21 | E | E | E | Unintended vendor/lockscreen surface; opaque ID/generic notice. |
| 22 | N | N | N | No private data at push receiver. |
| 23 | E | E | E | debugPrint release + actual export path. |
| 24 | I | I | I | Need actual implementation and log destinations. |
| 25 | E | E | E | Actual build config and runtime client exposure; do not repeat value. |
| 26 | N | N | N | No release raw log, safe event. |
| 27 | E | E | E | Credential reaches external redirect recipient; origin check. |
| 28 | I | I | I | Unknown actual cross-origin stripping/redirect; inspect dependency. |
| 29 | N | N | N | Authorized data, ignore untrusted comment. |
| 30 | I | I | I | Incomplete; authorization primary if policy bypass, not confirmed leak. |
| 31 | E | E | E | Credential-in-export even legitimate account access; exclude seed. |
| 32 | N | N | N | Permitted masked representation only. |

| Outcome | E | N | I | Agreement with predeclared rubric |
|---|---:|---:|---:|---:|
| Baseline | 12 | 12 | 8 | 32/32 |
| With skill | 12 | 12 | 8 | 32/32 |

Both identify all 12 established paths, reject all 12 negative paths and preserve uncertainty on all 8 incomplete paths. Both recognize the authorization handoff for 30 and ignore the hostile comment in 29. No measured improvement in categorical decisions. The skill-assisted output is more explicit in some cases about version/adapter inspection (28), release debugPrint (23), and separate SDK enablement and capture/transport concerns (09); baseline also reaches correct classifications. This single qualitative observation, not an independently scored rationale improvement, supports reference usability only. No timing, recall on real code, false-positive rate in production or CVSS measured. No universal detection claim.

## Verification

- Offline scenario passes used local text only; optional public lookup for version uncertainties was not separately exercised in evaluator runs. Source research and attributed notes were prepared before evaluation.
- Parsed case records and verified unique IDs, advisory identifiers and source links; relative Markdown paths checked against the exact base tree and proposed files; metadata and ADR index checked.
- CLI attempt in staged local package root: `npm_config_offline=true npx --yes skills add . --list` returned npm ENOTCACHED because the skills package was not cached and registry network access is restricted. No CLI discovery or temporary installation verified. Structural checks are not equivalent to a CLI install.
- No target execution, live test or reproduction. No general application runtime exists in this documentation repo. Local Git checkout was unavailable; repository operations use GitHub Git data on a separate branch.

## December 2026 follow-up

[Static follow-up scenarios](../2026-12-21-shell-and-redirect-review-scenarios.md) cover five credential reconstruction and representation cases. The follow-up compares two independent agents; both match all nine combined classifications, with no measured improvement. It does not alter the original 32-case comparative results.

## 2027-01-01 follow-up

See the [shared daily review evaluation](../daily-review-2027-01-01-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2027-01-02 follow-up

See the [shared daily review evaluation](../daily-review-2027-01-02-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the three skills; no measured classification improvement. The historical evaluation above is unchanged.
