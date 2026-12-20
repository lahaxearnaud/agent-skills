# Offline comparison — supply-chain-static-review

## Method and results

Predeclared 36 synthetic fixtures in [evaluation-scenarios.md](evaluation-scenarios.md). Two separate agent contexts received identical fixture text: generic baseline and skill-enabled (SKILL.md plus all eleven references). Neither received expected labels or other arm output; no browsing or fixture execution instructed or reported. Procedural isolation, not enforced network/ACL isolation. Outcomes compared mechanically to the predeclared key below.

| Arm | Correct | E | I | N |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 36/36 | 12 | 11 | 13 |
| With skill | 36/36 | 12 | 11 | 13 |

E established static weakness, I incomplete evidence, N not established on scoped path. Both arms agreed with the key. **No measured accuracy improvement** on this sample; ceiling effect. Qualitatively, skill arm explicitly identified source lines and blocked test path (S23), separated cache confidentiality from write poisoning (S29), and tied attestation policy to predicate and exact published bytes (S32); baseline also found the core issues. No separately scored quality metric.

[Baseline output](evaluation-baseline.tsv) · [Skill output](evaluation-with-skill.tsv).

| ID | Expected | Focus | Rationale |
| --- | --- | --- | --- |
| S01 | E | Composer registry origin | Noncanonical resolution exposes private name to public origin; bind name to exclusive source/fail closed. |
| S02 | N | Composer canonical name | No shown wrong-origin path. |
| S03 | I | Missing registry config | Need effective routing and registry policy, not public fallback assumption. |
| S04 | E | Lock callback | Affected version and untrusted lock reaches callback; upgrade. |
| S05 | N | Root-only repository metadata | Dependency declaration alone doesn't route root. |
| S06 | I | Composer plugin | Need plugin activation and actual stage. |
| S07 | E | npm scoped routing | Established origin policy failure; not proven malicious package. |
| S08 | N | npm locked clean | No identified origin/hook failure. |
| S09 | I | npm registry mirror | Need actual origin policy/resolver behavior. |
| S10 | E | Install credential | Static unauthorized transfer; not observed theft. |
| S11 | N | npm scripts disabled | Hook not reached. |
| S12 | I | Yarn cache | Need actual integrity and consuming trust. |
| S13 | E | pnpm frozen missing integrity | Affected frozen gap; upgrade and enforce hash. |
| S14 | N | pnpm explicit grant | Legitimate hook not weakness. |
| S15 | I | Dart git ref | Need resolved-ref, enforcement and actual update path. |
| S16 | E | Dart hosted hash | Enforce-lockfile; static policy breach. |
| S17 | N | Flutter example | No executed path for consumer. |
| S18 | I | Native plugin | Need resolved native graph and hook path. |
| S19 | E | Gradle repo | Bind exclusive content and fail closed. |
| S20 | N | Gradle exclusive | No shown wrong-source selection. |
| S21 | I | Pod install scripts | Need podspec and invocation. |
| S22 | E | Untrusted privileged checkout | Untrusted code with write token; separate privileges. |
| S23 | N | Modern checkout guard | No execution path in fixture. |
| S24 | I | PR permissions | Unsafe privilege candidate; request effective token and isolation. |
| S25 | E | Shell input | Shell code injection despite metadata-only intention. |
| S26 | N | Safe metadata | No untrusted code evaluation. |
| S27 | I | Cache boundary | Need actual cross-scope write/restore and consumer. |
| S28 | E | Artifact trust | Producer identity and privilege not bound. |
| S29 | N | Hosted cache restriction | No writer path to trusted cache. |
| S30 | E | Download hash | Control failure even if matching hash; pin reviewed expectation. |
| S31 | N | Digest gate | No demonstrated untrusted modification; no safety guarantee. |
| S32 | I | Attestation | Need expected subject and signer policy. |
| S33 | E | CDN policy | Control failure; not proof CDN compromised. |
| S34 | N | SCA alert only | Alert alone no finding. |
| S35 | I | Library consumer resolution | Need consumer evidence; hygiene separate. |
| S36 | N | Untrusted artifact data | No executable or privileged sink. |

## Constraints and packaging

Synthetic fixtures containing explicit contracts, not production audits; one run per arm, no blind holdout, statistical confidence or dynamic observation. No execution of audited project. Source URLs in case notes were normalized to consulted maintainer advisory pages after staging; no rule or scenario changes; no separate rerun for link-only edits. CLI attempted in temporary staged skill tree: `npm_config_offline=true npx --yes skills add . --list` → `ENOTCACHED`, missing cached npm package. Registry unavailable in this environment; CLI discovery and installation not verified. Metadata, local references and corpus structure checked separately. For future evaluation add blind ambiguous multi-file fixtures and score evidence-chain completeness, version/actor handling, remediation and false positives independently.
