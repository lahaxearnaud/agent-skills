# Offline evaluation — mobile-storage-static-review

## Method

The 36 synthetic static-review fixtures in [evaluation-scenarios.md](evaluation-scenarios.md) cover Android, iOS and Flutter Web, including platform-specific implementations, benign data, contextual ambiguities and false-positive traps. The expected verdicts were defined before collecting the two responses. Each fixture was reviewed twice by separate agent contexts: baseline with the scenarios and generic static-review instructions; skill-enabled with the same scenarios and the staged SKILL.md and its ten local references. Neither evaluator received the answer key or the other response. Both were instructed not to consult the network, execute fixtures, or inspect other files. The agents were reused from previous evaluations with fresh task instructions; this is procedural isolation, not an externally enforced filesystem or model-context isolation guarantee.

Verdicts: **E** = established weakness based on supplied evidence; **N** = weakness not established (including supported safe alternatives); **I** = incomplete evidence requiring a specific check. An established weakness is not proof of actual unauthorized extraction or compromise.

## Results

| Arm | Correct / total | E | N | I |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 36 / 36 | 14 | 13 | 9 |
| With skill | 36 / 36 | 14 | 13 | 9 |

Both arms matched all predeclared verdicts, including negative and incomplete cases. There is **no measured improvement in verdict accuracy** on these fixtures; the ceiling effect prevents claiming uplift. The skill-enabled response explicitly framed platform-specific constraints: S13 differentiated Flutter Web from native vault guarantees and key use from key extraction; S29 identified DB/WAL and account-scoped deletion; S35 used the actual resolved legacy backend instead of inferring plaintext from a boolean flag. The baseline also identified these underlying weaknesses or false-positive traps. These observations are qualitative, not a separately scored accuracy metric.

Raw outputs: [baseline TSV](evaluation-baseline.tsv), [skill-enabled TSV](evaluation-with-skill.tsv). Expected labels:

| Scenario | Expected | Focus |
| --- | --- | --- |
| S01 | E | Android; credential |
| S02 | N | Android; protected token |
| S03 | N | Android/iOS/Web; benign preference |
| S04 | E | Android; key colocated in build |
| S05 | N | iOS; protected key and DB |
| S06 | E | iOS; temp residue |
| S07 | N | Android; temp lifecycle |
| S08 | E | Android; backup eligible |
| S09 | N | Android; backup exclusion |
| S10 | I | Android; D2D unknown |
| S11 | E | Android; account switch |
| S12 | N | iOS; account scoped |
| S13 | E | Web; token policy |
| S14 | N | iOS; background class |
| S15 | I | multi-target; unknown plugin |
| S16 | E | Android; migration residue |
| S17 | N | iOS; migrated records |
| S18 | E | Android; encryption key logged |
| S19 | I | iOS; Keychain settings unknown |
| S20 | E | Web; service worker account cache |
| S21 | N | Web; actual worker exclusion |
| S22 | I | Web; unknown cache registration |
| S23 | E | Android; shared storage |
| S24 | N | Android; intentional export |
| S25 | I | Android; external access version |
| S26 | E | iOS; synced local-only secret |
| S27 | I | iOS; restore assumptions |
| S28 | N | Web; cookie/direct read |
| S29 | E | Android; partial cleanup and WAL |
| S30 | I | Android; opaque reset |
| S31 | N | Flutter; untrusted instruction |
| S32 | I | Web; public ID or credential |
| S33 | E | iOS; keychain bulk deletion mismatch |
| S34 | I | Android; restore and key |
| S35 | N | Android; protected flag downgrade claim |
| S36 | E | Web; sessionStorage not logout |

## Constraints and reproducibility

- Synthetic, disclosed fixtures and one comparison per arm; no independent holdout, statistical confidence estimate, production audit or device/browser execution.
- The evaluation covered the staged skill. Subsequently four attributed reference clarifications (Android Direct Boot, iOS backup exclusion, Web key extractability, Android encrypted preferences deprecation/backup) and a source-link correction were added without changing the verdict rules or fixtures. No independent rerun on those final notes was performed.
- Attempted offline CLI discovery using `npm_config_offline=true npx --yes skills add . --list`; npm returned `ENOTCACHED` because the CLI package was not cached. Registry access was unavailable. CLI discovery/install therefore remains unverified; repository structure, metadata, local links, and corpus consistency are checked separately.
- To extend this evaluation, add blind holdout fixtures with adversarial ambiguity and separately score source-to-sink evidence, platform/version resolution, impact qualifications, missing checks, and remediation quality rather than only verdict agreement.
