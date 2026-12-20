# ci

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-040 — dawidd6 artifact selection

- Source: [GHSA-5xr6-xhww-33m4](https://github.com/advisories/GHSA-5xr6-xhww-33m4); published 2024-11-24; consulted 2026-12-20; Public security advisory.
- Versions: <6; correction 6; allow_forks false mitigation.
- Actor/conditions: Fork author publishes matching artifact.
- Mechanism: Fork artifacts searched by default.
- Reported/conditional impact: Privileged consumer may execute altered artifact.
- Control and limitations: Bind repository/run/commit; downloading alone not execution..

## SC-041 — Actions artifact extraction

- Source: [GHSA-cxww-7g56-2vh6](https://github.com/advisories/GHSA-cxww-7g56-2vh6); published 2024-09-02; consulted 2026-12-20; Public security advisory.
- Versions: action >=4.0.0,<4.1.3; toolkit >=2.0.0,<2.1.2; correction 4.1.3; toolkit 2.1.2.
- Actor/conditions: Malicious artifact producer and vulnerable extraction.
- Mechanism: Archive path traversal.
- Reported/conditional impact: Arbitrary overwrite.
- Control and limitations: Upgrade; isolate extraction; GHSA-6q32-hq47-5qq3 same CVE. Related: [1](https://github.com/advisories/GHSA-6q32-hq47-5qq3).

## SC-043 — actions/attest workflow

- Source: [actions/attest workflow 2026-09-16](https://securitylab.github.com/advisories/GHSL-2026-225_actions_attest/); published 2026-09-16; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: Tested 60c8019; correction Fix #488 Sept 14.
- Actor/conditions: Fork author controls first workflow/artifact.
- Mechanism: Artifact-supplied branch used in privileged push.
- Reported/conditional impact: Repository integrity risk.
- Control and limitations: Verify producer identity, branch and content; split privileges alone insufficient..

## SC-044 — Jellyfin Actions injection

- Source: [Jellyfin Actions injection 2023-06-27](https://securitylab.github.com/advisories/GHSL-2023-107_Jellyfin/); published 2023-06-27; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: Tested 10.8.10; correction Fix June 19.
- Actor/conditions: Fork controls branch name in pull_request_target.
- Mechanism: Expression inserted into shell text.
- Reported/conditional impact: Runner execution/secret leakage possible.
- Control and limitations: Pass as quoted data and restrict privileges; not application RCE..

## SC-045 — Tautulli workflow

- Source: [Tautulli workflow 2021-02-24](https://securitylab.github.com/advisories/GHSL-2021-016-Tautulli-workflows/); published 2021-02-24; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: Tested workflow changeset; correction Fix 2021-01-18.
- Actor/conditions: PR branch author and privileged shell.
- Mechanism: Branch rendered in bash.
- Reported/conditional impact: Potential repo modification/secret leak.
- Control and limitations: Pass data safely; privilege must be shown..

## SC-046 — ToolJet release workflow

- Source: [GHSA-74h3-686h-cmvf](https://github.com/ToolJet/ToolJet/security/advisories/GHSA-74h3-686h-cmvf); published 2026-11-13; consulted 2026-12-20; Public security advisory.
- Versions: <=3.21.61-beta; correction >=3.21.96-LTS.
- Actor/conditions: PR author; qualifying release merge.
- Mechanism: Title rendered into shell with privileged token.
- Reported/conditional impact: Potential CI/release integrity compromise.
- Control and limitations: Quoted env and least privileges; merge required..

## SC-048 — Emissary workflow inputs

- Source: [GHSA-3g6g-gq4r-xjm9](https://github.com/NationalSecurityAgency/emissary/security/advisories/GHSA-3g6g-gq4r-xjm9); published 2026-04-06; consulted 2026-12-20; Public security advisory.
- Versions: 5.10.0–8.38.0; correction 8.39.0.
- Actor/conditions: Repo writer dispatches workflow.
- Mechanism: Inputs rendered into shell.
- Reported/conditional impact: CI execution and downstream integrity risk.
- Control and limitations: Upgrade and data separation; not public outsider..
