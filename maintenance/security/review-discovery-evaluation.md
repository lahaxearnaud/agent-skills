# Evaluation of the cross-skill detection playbooks

## Protocol

Two separate agent contexts received the identical [14 synthetic scenarios](review-discovery-scenarios.md). Baseline used the original review packages at commit `0578d397469e85a495cb94d7ff84991ce4fa1b9b`; enhanced used the packages with the discovery additions. Both were asked for up to three search anchors, the strongest supported path, a contrast and a material missing premise. Neither was given the expected decisions or the other arm output. No online lookup or application/payload execution was instructed or reported. Separation is procedural, not enforced by an ACL. This is a one-run per arm qualitative evaluation with an author-selected, non-blind sample; fixtures explicitly state important premises.

[Original output](review-discovery-baseline-results.md) · [Enhanced output](review-discovery-enhanced-results.md).

## Observations

| Metric (manually reviewed against given fixture text) | Original | Enhanced |
| --- | ---: | ---: |
| Scenarios with concrete search anchors | 14/14 | 14/14 |
| Scenarios identifying main suspicious path / boundary | 14/14 | 14/14 |
| Scenarios naming a relevant counterexample | 14/14 | 14/14 |
| Scenarios identifying a material unknown | 14/14 | 14/14 |

Both arms found the important path in all scenarios. No measured improvement in these coverage counts, precision, recall or latency. Enhanced responses more often offer executable regex alternatives (e.g. `allowBackup|fullBackupContent|dataExtractionRules` for storage and `NPM_TOKEN|NODE_AUTH_TOKEN` for CI), distinguish exact field identity and ordering, and explicitly preserve the missing shell grammar/quoting link in RCE fixture 8. This qualitative observation is not a separately scored metric; the baseline also provided useful evidence-aware answers. Both correctly kept open-redirect final parser behavior conditional, and avoided claiming actual theft or execution.

No real project was searched by the agents. Separate mechanical check ran all 85 literal commands against each corresponding suspicious synthetic fragment; each found the intended file. It establishes syntactic validity and smoke-test discoverability of the example only. The reproducible [smoke checker](check-review-discovery.py) also matched 39/85 contrasting control snippets. This is expected for discovery anchors, not a measured false-positive rate of the reviewer. Similar safe code can match, and custom APIs, aliases, generated code and runtime-specific behavior may escape regex scans. The role of the playbook is to make the search process repeatable and to guide the deeper evidence trace, not to classify matches.

For a stronger follow-up, hold out real multi-file minimized cases (including no-keyword variants), score evidence-chain completeness, search precision/recall, false positive handling, elapsed time and tokens with independent evaluators, and repeat across models.
