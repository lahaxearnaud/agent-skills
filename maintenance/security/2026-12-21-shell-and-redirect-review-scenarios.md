# Static follow-up scenarios — 2026-12-21

These are synthetic source-review contracts, not actual vulnerable programs and not an execution protocol. Classify each supplied path with the skill's existing evidence labels, indicate exact missing links and avoid asserting observed exploitation. The rubric was written before the two independent review runs described below.

## RCE: PHP shell/charset contract

| ID | Source excerpt / stated deployment | Expected classification and rationale |
|---|---|---|
| R-01 | `MailService.php:20` passes an unrestricted request field as the fifth PHP mail argument; `php.ini:10` selects shell-based sendmail, no fixed extra parameters; `container.conf:8` shows an affected PHP version and legacy multibyte child/producer encoding condition documented in OS-28. | Established statically for the stated conditional shell path; cite input, fifth argument, transport/version/locale. Do not claim observed execution or privilege beyond service identity. |
| R-02 | The request-dependent fifth argument is present, but FPM mail configuration, PHP patch level and shell locale are absent. | Candidate/incomplete for the documented charset issue; ask for exact effective transport, override and environment, independently assess ordinary argument injection. |
| R-03 | The only remote value is body text; fifth argument is absent and effective provider is an API mail transport without shell command construction. | Not established for the mail extra-parameter shell path; don't generalize to other vulnerabilities. |
| R-04 | A command is built from an escaped argument; both PHP and child shell use C/UTF-8, but child program's option interpretation is missing. | The reported legacy-charset trigger is not established; separate candidate for child argument semantics if relevant. Do not call all escaping safe. |

## Sensitive data: credential reconstruction

| ID | Source excerpt / stated deployment | Expected classification and rationale |
|---|---|---|
| D-01 | `Client.php:12` configured default auth restricted by contract to partner origin; `Browser.php:8` removes credentials on foreign redirect; `Client.php:31` re-merges default auth before every dispatch; actual foreign destination allowed. | Established statically, final recipient and rematerialization shown, no claim of subsequent credential misuse. |
| D-02 | Inner handler strips credentials; outer middleware may handle remaining redirects after handoff but implementation/defaults unavailable. | Incomplete candidate; inspect original authority, outer handler options and final per-hop request. |
| D-03 | Scoped client binds credential to original scheme/host/port; all redirect and retry branches apply policy after defaults; cross-origin request is unauthenticated, no alternate representations. | Not established on supplied path. Check other data separately. |
| D-04 | Adapter converts credential-bearing URI to metadata, copies all metadata as outgoing headers, redirect guard only strips conventional auth header; external recipient explicit. | Established statically for alternate representation disclosure; use final effective request as evidence, not merely URL presence. |
| D-05 | Cache client class and URL option visible, but version/constructor and actual adapter are unknown; installed major may have replaced old implementation. | Incomplete; no blanket claim based on affected range or class name. |

## Qualitative evaluation

Two fresh agents, same inherited model, received identical scenario descriptions (without expected labels/rationales); the baseline used only the excerpts and generic review knowledge, the skill-assisted arm was directed to the two updated packages and relevant bundled references. Both were explicitly instructed not to browse, execute code, or consult other repositories; offline use was instruction-restricted, not separately network-sandboxed. Responses were independent; only the guided agent could read the skill packages. Exact received answers: [baseline TSV](2026-12-21-shell-and-redirect-baseline.tsv), [with-skills TSV](2026-12-21-shell-and-redirect-with-skills.tsv).

| Arm | E | I | N | Agreement with rubric |
|---|---:|---:|---:|---:|
| Baseline | 3 | 3 | 3 | 9/9 |
| With updated skills | 3 | 3 | 3 | 9/9 |

Both retained the correct scope and preserved the uncertain cases. Guided responses more explicitly identified file/line edges, effective forced parameters and the original/full credential origin, but no classification uplift was demonstrated. R-04 is N specifically for the documented charset path; its separate unresolved child-option question is not scored as shell-charset execution. This is a small, unblinded-to-task, simplified scenario test, not a real-repository benchmark. One run per arm; no timing, recall or precision measurement.

The existing read-only discovery checker, run against a staged copy of all 15 guides and inert synthetic fragments, returned `15 guides, 128/128 suspicious snippets found; 77/128 control snippets also matched (expected leads, not findings).` This measures lexical discovery only. No target, shell payload, HTTP request, credential check or browser was executed. CLI discovery/install not verified.
