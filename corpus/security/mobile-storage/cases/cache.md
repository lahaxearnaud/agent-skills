# cache — 3 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-025 — Keeper Password & Data Vault iOS

- Source: [Fox-IT-2013-Keeper-5.3](https://blog.fox-it.com/2013/04/05/security-advisory-unencrypted-storage-of-confidential-information-in-keeper-password-data-vault-v5-3-for-ios/) (firsthand research; publication 2013-04-05; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: 5.3 tested; earlier versions unknown. Fixed: 6.0 vendor-reported, not verified by researcher.
- Actor/conditions: Actor with filesystem access; report explicitly refers to jailbroken devices of historical era.
- Mechanism: TLS request data including master password and vault entries persisted unencrypted in native cache SQLite and WAL files across reboot.
- Attributed effect: Confidentiality of local cache lost under filesystem access.
- Control: Avoid caching sensitive responses/requests, purge existing copies, upgrade and rotate exposed credentials where warranted.
- Limits: Researcher did not verify fix/other platforms; OS behavior historical.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-028 — Apple CFNetwork private browsing cache

- Source: [CVE-2014-4460](https://support.apple.com/en-la/103651) (vendor advisory; publication 2014-11 (release); consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: iOS versions affected before 8.1.1 on supported devices; exact introduction not stated. Fixed: 8.1.1.
- Actor/conditions: User leaves private browsing on affected OS.
- Mechanism: Web cache not completely cleared; caching behavior changed.
- Attributed effect: Browsing data may remain.
- Control: Upgrade; explicitly control cache and sensitive persistence in app rather than rely on UI mode.
- Limits: Historical OS issue; no proof application fault or ordinary third-party access.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-031 — Angular service worker

- Source: [CVE-2026-50184 / GHSA-95qp-cmmw-mgqv](https://github.com/advisories/GHSA-95qp-cmmw-mgqv) (GitHub Reviewed advisory; publication 2026-05-28; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <=18.2.14; 19/20/21 next.0 to <19.2.23/20.3.22/21.2.15; 22 next.0 to <22.0.0-rc.2. Fixed: 19.2.23 / 20.3.22 / 21.2.15 / 22.0.0-rc.2; none listed for <=18.
- Actor/conditions: Service worker registered, matched asset group and explicit per-request cache/credential options.
- Mechanism: Request reconstruction drops credentials/cache mode; private response may persist in client cache.
- Attributed effect: Potential post-logout private state, plus unintended credentials under separate conditions.
- Control: Upgrade, exclude sensitive dynamic responses from worker cache, invalidate scoped storage.
- Limits: Applicability to Flutter Web relies on actual worker, not Angular installed elsewhere.
- Transfer: Transfer to Flutter Web only if same storage API/worker/browser mechanism and conditions are present.
