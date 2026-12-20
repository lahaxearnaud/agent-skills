# backup — 2 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-022 — AliasVault app

- Source: [CVE-2026-2974](https://nvd.nist.gov/vuln/detail/cve-2026-2974) (CVE record plus reported issue; publication 2026-02; consulted 2026-12-20). [Related source 1](https://github.com/aliasvault/aliasvault/issues/1497). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <=0.25.3. Fixed: 0.26.0.
- Actor/conditions: Local actor can access backup/transfer data; high complexity as record states.
- Mechanism: Authentication metadata and API tokens in preferences not excluded by backup rules.
- Attributed effect: Exposure of session data; vendor says master password still required to decrypt vault.
- Control: Upgrade; exclude specific secret-bearing file and verify cloud/device transfer rules, protect tokens.
- Limits: Android-specific XML issue; do not transpose to iOS or claim vault plaintext.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-023 — Samsung Smart Switch

- Source: [CVE-2025-21060](https://nvd.nist.gov/vuln/detail/cve-2025-21060) (CVE record; publication 2025-10; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <3.7.67.2. Fixed: 3.7.67.2.
- Actor/conditions: Local actor; user interaction required.
- Mechanism: Backup copies of application data stored cleartext in transfer utility.
- Attributed effect: Access to backup data reported possible.
- Control: Upgrade utility; app review should exclude sensitive representations and evaluate actual backup destination.
- Limits: OS/utility defect, not proof app code at fault; backend details unknown.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.
