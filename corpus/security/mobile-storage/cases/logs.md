# logs — 1 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-032 — region PAY Android

- Source: [CVE-2025-52580](https://github.com/advisories/GHSA-6wqx-xqgf-x98m) (CVE record via unreviewed GHSA; publication 2025-07-22; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <1.5.28. Fixed: 1.5.28 threshold.
- Actor/conditions: Attacker has access to app logs.
- Mechanism: Sensitive user info written to logs per JVN/CVE.
- Attributed effect: Local log disclosure conditional on access.
- Control: Upgrade, redact before logging and remediate retained logs.
- Limits: Record lacks field names, exact logging API and reader details; local storage copy only.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.
