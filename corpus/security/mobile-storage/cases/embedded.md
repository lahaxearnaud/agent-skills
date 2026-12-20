# embedded — 2 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-013 — react-native-keys

- Source: [CVE-2025-45001](https://github.com/advisories/GHSA-fj44-h6xw-896g) (GitHub Reviewed advisory; publication 2025-06-09; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <=0.7.11. Fixed: none listed.
- Actor/conditions: Actor can obtain distributed compiled binary.
- Mechanism: Cipher information and encoded chunks are present together in native binary.
- Attributed effect: Secret recovery reported through static inspection; backend impact conditional on credential privileges.
- Control: Do not deliver privileged shared secrets; use server-held credentials, rotate/revoke exposed values.
- Limits: No actual binary analysis; public IDs not secrets.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-016 — Gardyn mobile app

- Source: [CVE-2025-10681](https://github.com/cisagov/CSAF/blob/develop/csaf_files/OT/white/2026/icsa-26-055-03.json) (CISA advisory; publication 2026-04-03 (CVE publication); consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: app <2.11.0; associated cloud API <2.12.2026 per CSAF. Fixed: supported updated app; affected threshold 2.11.0.
- Actor/conditions: Distributed client contains storage credentials with broad grants and insufficient expiry.
- Mechanism: Hardcoded credentials in app and firmware; permissions exceed end-user needs.
- Attributed effect: Potential unauthorized production storage-container access.
- Control: Upgrade, remove static secrets from client, restrict short-lived grants server-side; revoke older grants.
- Limits: No actual values retained; scope is credential embedding, not storage backend.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.
