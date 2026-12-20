# cleartext — 5 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-011 — Mindwtr mobile

- Source: [GHSA-8x25-76x5-jgmr (CVE-2026-107857)](https://github.com/dongdongbh/Mindwtr/security/advisories/GHSA-8x25-76x5-jgmr) (maintainer advisory; publication 2026-07-28; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <1.1.5. Fixed: 1.1.5.
- Actor/conditions: Actor with readable local store/backup; user configured sync/WebDAV.
- Mechanism: Cloud bearer token and WebDAV password written unencrypted to AsyncStorage SQLite.
- Attributed effect: Token could permit read/write cloud tasks/attachments as reported.
- Control: Upgrade; move secrets to suitable platform store; migrate and clear old representation.
- Limits: No claim arbitrary application reads sandbox or every backup is unencrypted.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-014 — Datadog Android

- Source: [CVE-2026-47362](https://github.com/advisories/ghsa-98h7-6m49-37qg) (CVE record via unreviewed GHSA; publication 2026-08-07; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: unknown. Fixed: unknown.
- Actor/conditions: Read access to private database e.g. privileged forensic access or misconfigured backup; not ordinary unrelated app.
- Mechanism: Room notification and recent-search SQLite stores lack application encryption per advisory.
- Attributed effect: Operational metadata and sensitive query contents potentially readable; advisory calls it hardening.
- Control: Minimize cache, enforce retention and backup exclusions; encrypt where threat policy requires with separately protected key.
- Limits: No fix/version or ordinary sandbox bypass reported; distinguish storage hardening from exploit.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-015 — Gallagher Command Centre Mobile Client Android/iOS

- Source: [CVE-2025-47147](https://www.security.gallagher.com/en-GB/Security-Advisories/CVE-2025-47147) (vendor advisory; publication 2026-03-03 (CVE publication); consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <9.40.123. Fixed: 9.40.123 threshold.
- Actor/conditions: Access to logged-in operator's mobile device under local/high-privilege conditions.
- Mechanism: Session token stored cleartext; vendor does not specify backend.
- Attributed effect: Token extraction and limited-duration access reported possible; no active exploitation known to vendor.
- Control: Upgrade; use correct credential store and bounded lifetime/revocation.
- Limits: Exact file path/backend not specified.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-029 — OpenC3 COSMOS open-source edition

- Source: [CVE-2024-47529 / GHSA-4xqv-47rm-37mm](https://github.com/advisories/ghsa-4xqv-47rm-37mm) (GitHub Reviewed advisory; publication 2024-10-02; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <5.19.0. Fixed: 5.19.0.
- Actor/conditions: Same-origin script capability (separate XSS in report) or local storage reader.
- Mechanism: User password stored unencrypted in browser localStorage.
- Attributed effect: Potential password disclosure through same-origin script access.
- Control: Upgrade; never persist user password in script-readable storage.
- Limits: Enterprise edition excluded; separate XSS not inferred in Flutter Web.
- Transfer: Transfer to Flutter Web only if same storage API/worker/browser mechanism and conditions are present.

## MS-030 — freeCodeCamp browser JWT

- Source: [GHSA-qf62-hv7h-v8m8](https://github.com/freeCodeCamp/freeCodeCamp/security/advisories/GHSA-qf62-hv7h-v8m8) (maintainer advisory; publication 2025-06-25; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: staging/production (no version). Fixed: staging/production per advisory; exact release unknown.
- Actor/conditions: User session; same-origin script capability or insecure transport as separate conditions.
- Mechanism: JWT access token accessible in session storage/cookie; HttpOnly and Secure absent per report.
- Attributed effect: Conditional session token theft; no direct XSS from storage.
- Control: Use appropriate server-managed Secure/HttpOnly cookie where architecture permits; CSRF and expiry separately.
- Limits: No exact version or demonstrated generic XSS; cookie and Web Storage differ.
- Transfer: Transfer to Flutter Web only if same storage API/worker/browser mechanism and conditions are present.
